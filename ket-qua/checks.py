"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _corners_2d(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    return [(box["x"] + c * u - s * v, box["y"] + s * u + c * v)
            for u, v in ((box["l"] / 2, box["w"] / 2), (-box["l"] / 2, box["w"] / 2),
                         (-box["l"] / 2, -box["w"] / 2), (box["l"] / 2, -box["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return q
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + (a["w"] + b["w"]) / 2 + 1.0:
        return 0.0
    inter = _clip_poly(_corners_2d(a), _corners_2d(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    union_area = a["l"] * a["w"] + b["l"] * b["w"] - inter_area
    return inter_area / union_area if union_area > 0 else 0.0


def _above_ground_points(box, ctx, margin=0.25):
    pts = ctx.points_in_box(box)
    if len(pts) == 0:
        return pts
    ground = ctx.ground_z(box)
    z_thr = (ground + margin) if ground is not None else (box["z"] - box["h"] / 2 + margin)
    return pts[pts[:, 2] > z_thr]


def _object_cluster_points(box, ctx, margin=0.25):
    """Above-ground points near box (isotropic XY radius), excluding neighbor cuboids."""
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    z = ctx.points[:, 2]
    ground = ctx.ground_z(box)
    z_min = (ground + margin) if ground is not None else (box["z"] - box["h"] / 2 + margin)
    z_max = box["z"] + box["h"] / 2
    r = max(box["l"], box["w"]) / 2 + 0.25
    mask = (dx * dx + dy * dy <= r * r) & (z > z_min) & (z <= z_max)
    for other in ctx.neighbors(box, radius=r + 10.0):
        odx = ctx.points[:, 0] - other["x"]
        ody = ctx.points[:, 1] - other["y"]
        oc, os_ = math.cos(other["yaw"]), math.sin(other["yaw"])
        ou = np.abs(oc * odx + os_ * ody)
        ov = np.abs(-os_ * odx + oc * ody)
        mask &= ~((ou <= other["l"] / 2) & (ov <= other["w"] / 2) & (np.abs(z - other["z"]) <= other["h"] / 2))
    return ctx.points[mask]


def _pca_axis(pts, min_span):
    if len(pts) < 25:
        return None
    xy = pts[:, :2] - np.mean(pts[:, :2], axis=0)
    cov = np.cov(xy, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    lam2, lam1 = float(eigvals[0]), float(eigvals[1])
    if lam2 <= 1e-6 or (lam1 / lam2) < 3.5:
        return None
    vec = eigvecs[:, 1]
    proj = xy @ vec
    span = float(np.percentile(proj, 95) - np.percentile(proj, 5))
    if span < min_span:
        return None
    return math.atan2(float(vec[1]), float(vec[0]))


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_overlap(box, ctx):
    """Flag duplicate/overlapping cuboids with BEV-IoU > 0.30 and vertical overlap."""
    for other in ctx.neighbors(box, radius=20.0):
        if abs(box["z"] - other["z"]) < (box["h"] + other["h"]) / 2 and _bev_iou(box, other) > 0.30:
            return ["E6"]
    return []


def rule_ground_only(box, ctx):
    """Flag ghost cuboids (>= 5 pts) whose points lie in a flat ground slice."""
    pts = ctx.points_in_box(box)
    if len(pts) < 5:
        return []
    z_span = float(np.percentile(pts[:, 2], 95) - np.percentile(pts[:, 2], 5))
    if z_span > 0.45:
        return []
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    above = pts[pts[:, 2] > ground + 0.25]
    if len(above) < 3 or (len(above) / len(pts)) < 0.15:
        return ["E6"]
    return []


def rule_yaw_pca(box, ctx):
    """Flag elongated objects whose heading deviates > 30 deg from cluster major PCA axis."""
    if box["cls"] == "Pedestrian" or (box["l"] / box["w"]) < 1.5:
        return []
    theta = _pca_axis(_object_cluster_points(box, ctx, margin=0.25), 0.55 * box["l"])
    if theta is None:
        return []
    diff = abs(theta - box["yaw"]) % math.pi
    diff = min(diff, math.pi - diff)
    return ["E1"] if diff > math.radians(30) else []


def rule_center_offset(box, ctx):
    """Flag cuboids whose center is shifted > 0.35 m vs surrounding object cluster."""
    dx = ctx.points[:, 0] - box["x"]
    dy = ctx.points[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = c * dx + s * dy
    v = -s * dx + c * dy
    z = ctx.points[:, 2]

    ground = ctx.ground_z(box)
    z_min = (ground + 0.25) if ground is not None else (box["z"] - box["h"] / 2 + 0.25)
    z_max = box["z"] + box["h"] / 2 + 0.4
    hl, hw = box["l"] / 2, box["w"] / 2
    mask = (np.abs(u) <= hl + 0.7) & (np.abs(v) <= hw + 0.5) & (z > z_min) & (z <= z_max)

    for other in ctx.neighbors(box, radius=box["l"] + 4.0):
        odx = ctx.points[:, 0] - other["x"]
        ody = ctx.points[:, 1] - other["y"]
        oc, os_ = math.cos(other["yaw"]), math.sin(other["yaw"])
        ou = np.abs(oc * odx + os_ * ody)
        ov = np.abs(-os_ * odx + oc * ody)
        in_other = (ou <= other["l"] / 2) & (ov <= other["w"] / 2) & (np.abs(z - other["z"]) <= other["h"] / 2)
        mask &= ~in_other

    if np.count_nonzero(mask) < 20:
        return []
    u_sel, v_sel = u[mask], v[mask]
    in_box = (np.abs(u_sel) <= hl) & (np.abs(v_sel) <= hw)
    outside_ratio = float(np.count_nonzero(~in_box)) / len(u_sel)
    u_mid = 0.5 * float(np.percentile(u_sel, 5) + np.percentile(u_sel, 95))
    v_mid = 0.5 * float(np.percentile(v_sel, 5) + np.percentile(v_sel, 95))

    min_out = 0.12 if box["cls"] == "Pedestrian" else 0.08
    min_shift = 0.30 if box["cls"] == "Pedestrian" else 0.35
    return ["E7"] if outside_ratio >= min_out and math.hypot(u_mid, v_mid) > min_shift else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
