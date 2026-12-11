"""Read-only structural checks for Minh's lo3/lo4 QC rows; no grading or hash mutation."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re
import sys

FIELDS = 'lot frame box_id class lot_sha256 reviewer code level note'.split()
CLASSES = {'Car', 'Truck', 'Bus', 'Cyclist', 'Pedestrian'}


def check(path):
    errors = []
    with Path(path).open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle, strict=True)
        header = reader.fieldnames or []
        if len(set(header)) != len(header) or not set(FIELDS) <= set(header):
            return ['Header thieu cot bat buoc hoac trung cot.'], Counter()
        rows = []
        for row in reader:
            line = reader.line_num
            if None in row or None in row.values():
                errors.append(f'Dong {line}: so cot khong khop header.')
                continue
            rows.append((line, {k: v.strip() for k, v in row.items()}))
    identities = Counter((r['lot'], r['frame'], r['box_id']) for _, r in rows)
    counts = Counter()
    for line, row in rows:
        if row['lot'] not in {'lo3', 'lo4'}:
            continue
        counts[row['lot']] += 1
        problems = []
        if row['reviewer'] != 'P2':
            problems.append('reviewer phai la P2')
        if row['code'] == 'OK':
            if row['level']:
                problems.append('OK phai de trong level')
        elif row['code'] in {f'E{i}' for i in range(1, 9)}:
            if row['level'] not in {'nang', 'chinh', 'nhe'}:
                problems.append('E1-E8 can level nang/chinh/nhe')
        else:
            problems.append('code phai la OK hoac E1-E8')
        if not re.fullmatch(r'[a-f0-9]{64}', row['lot_sha256']):
            problems.append('lot_sha256 khong hop le')
        if not re.fullmatch(r's\d{2}f\d{2}', row['frame']):
            problems.append('frame sai dinh dang')
        if not re.fullmatch(r'p[1-9]\d*', row['box_id']):
            problems.append('box_id sai dinh dang')
        if row['class'] not in CLASSES:
            problems.append('class khong hop le')
        if identities[row['lot'], row['frame'], row['box_id']] > 1:
            problems.append('trung identity lot/frame/box_id')
        errors.extend(f'Dong {line} ({row["lot"]}/{row["frame"]}/{row["box_id"]}): {p}.' for p in problems)
    for lot in ('lo3', 'lo4'):
        if not counts[lot]:
            errors.append(f'{lot}: chua co dong QC nao.')
        hashes = {r['lot_sha256'] for _, r in rows if r['lot'] == lot}
        if len(hashes) > 1:
            errors.append(f'{lot}: co nhieu lot_sha256, kiem tra tron phien ban.')
    return errors, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('qc', type=Path)
    args = parser.parse_args()
    try:
        errors, counts = check(args.qc)
    except (OSError, UnicodeError, csv.Error) as exc:
        print(f'Khong doc duoc CSV: {exc}', file=sys.stderr)
        return 2
    print(f'P2: lo3={counts["lo3"]}, lo4={counts["lo4"]} dong; file khong bi sua.')
    for lot in ('lo3', 'lo4'):
        if counts[lot] < 8:
            print(f'Luu y {lot}: duoi 8 dong; can du lieu population de xac dinh qc_shortfall.')
    if errors:
        print('\n'.join(errors))
        return 1
    print('Dat kiem tra hinh thuc P2. Chua xac minh quan sat, seed, ban kinh hay hash voi JSON cuoi.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
