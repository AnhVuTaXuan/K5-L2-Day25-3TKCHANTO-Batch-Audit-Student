"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

def _yaw_diff(a, b):
    d = abs(a - b) % math.tau
    return min(d, math.tau - d)


def batch_rule_base(lot, ctx):
    """Compare box base against local ground_z (fallback REF_BASE) per class."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        values = [base(b) for b in group]
        med_base = round(statistics.median(values), 3)
        evidence[f"median_base_{cls.lower()}"] = med_base
        evidence[f"n_{cls.lower()}"] = len(group)
        gz_diffs = [base(b) - gz for b in group if (gz := ctx.ground_z(b)) is not None]
        if len(gz_diffs) >= 12:
            med_diff = round(statistics.median(gz_diffs), 3)
            evidence[f"median_base_minus_gz_{cls.lower()}"] = med_diff
            evidence[f"n_gz_{cls.lower()}"] = len(gz_diffs)
            if abs(med_diff) > 0.30:
                flag = True
        elif len(group) >= 12 and abs(med_base - ref) > 0.30:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """Check median l/w/h, Table 4.3 compliance, and E3 rate per class."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        med_l = round(statistics.median(b["l"] for b in group), 3)
        med_w = round(statistics.median(b["w"] for b in group), 3)
        med_h = round(statistics.median(b["h"] for b in group), 3)
        in_43 = sum(
            all(low <= b[k] <= high for k, (low, high) in zip("lwh", bounds))
            for b in group
        ) / len(group)
        e3_rate = sum(bool(rule_size(b, ctx)) for b in group) / len(group)
        key = cls.lower()
        evidence[f"n_{key}"] = len(group)
        evidence[f"median_lwh_{key}"] = [med_l, med_w, med_h]
        evidence[f"in_table_4_3_{key}"] = round(in_43, 3)
        evidence[f"e3_rate_{key}"] = round(e3_rate, 3)
        if len(group) >= 12 and (in_43 < 0.15 or e3_rate > 0.30):
            flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx):
    """Check global XY shift via points_in offsets and above-ground point capture gain."""
    evidence = {}
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        dxs, dys = [], []
        for b in group:
            pts = ctx.points_in(b)
            if len(pts) >= 5:
                dxs.append(b["x"] - float(np.mean(pts[:, 0])))
                dys.append(b["y"] - float(np.mean(pts[:, 1])))
        if len(dxs) >= 5:
            key = cls.lower()
            evidence[f"median_box_minus_pts_x_{key}"] = round(statistics.median(dxs), 3)
            evidence[f"median_box_minus_pts_y_{key}"] = round(statistics.median(dys), 3)

    patches = []
    for b in lot:
        pts = ctx.points(b["frame"])
        gz = ctx.ground_z(b)
        z_min = gz + 0.20 if gz is not None else b["z"] - b["h"] / 2 + 0.20
        z_max = b["z"] + b["h"] / 2 + 0.30
        dx_a, dy_a = pts[:, 0] - b["x"], pts[:, 1] - b["y"]
        rad = max(b["l"], b["w"]) / 2 + 1.2
        m = (np.abs(dx_a) <= rad) & (np.abs(dy_a) <= rad) & (pts[:, 2] >= z_min) & (pts[:, 2] <= z_max)
        if np.any(m):
            patches.append((b["l"] / 2, b["w"] / 2, dx_a[m], dy_a[m], math.cos(b["yaw"]), math.sin(b["yaw"])))

    def capture(dx, dy):
        tot = 0
        for hl, hw, px, py, c, s in patches:
            rx, ry = px - dx, py - dy
            u = np.abs(c * rx + s * ry)
            v = np.abs(-s * rx + c * ry)
            tot += int(np.count_nonzero((u <= hl) & (v <= hw)))
        return tot

    base_pts = capture(0.0, 0.0)
    best = (base_pts, 0.0, 0.0)
    for step_x in range(-6, 7):
        for step_y in range(-6, 7):
            dx, dy = step_x * 0.1, step_y * 0.1
            cnt = capture(dx, dy)
            if cnt > best[0]:
                best = (cnt, round(dx, 2), round(dy, 2))
    gain_ratio = (best[0] - base_pts) / base_pts if base_pts > 0 else 0.0
    evidence["above_ground_pts_base"] = base_pts
    evidence["best_shift_dx"] = best[1]
    evidence["best_shift_dy"] = best[2]
    evidence["best_shift_pts"] = best[0]
    evidence["pts_gain_ratio"] = round(gain_ratio, 3)
    flag = math.hypot(best[1], best[2]) >= 0.25 and gain_ratio >= 0.20
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """Heuristic: Cyclist reversed (>135 deg) vs nearest Car within 8 m (must verify in camera)."""
    opp, total, examples = 0, 0, []
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [nb for nb in ctx.neighbors(b, 8.0) if nb["label"] == "Car"]
        if not cars:
            continue
        nearest = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        total += 1
        deg = math.degrees(_yaw_diff(b["yaw"], nearest["yaw"]))
        if deg > 135.0:
            opp += 1
            if len(examples) < 5:
                examples.append(f"{b['frame']}:{b['box_id']}({deg:.0f}deg)")
    rate = round(opp / total, 3) if total else 0.0
    evidence = {
        "cyclist_vs_car8m_pairs": total,
        "opposite_gt135_count": opp,
        "opposite_rate": rate,
        "sample_boxes": examples,
    }
    flag = total >= 10 and rate > 0.35
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries = []
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
