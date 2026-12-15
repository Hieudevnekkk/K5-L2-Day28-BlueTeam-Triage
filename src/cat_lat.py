#!/usr/bin/env python3
"""Cắt lát recall v1/v2 (khớp BEV IoU >= 0,3 như evalkit). Chỉ in số tổng hợp.

Cách chạy (từ gốc repo):
  python src/cat_lat.py [--pack student_pack]
"""
import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from evalkit import SEQS, load_seq
from evalkit.core import match_all

# Tên class lấy từ hướng dẫn cuboid Ngày 24, không có trong gói dữ liệu.
CLASS_NAME = {1: "Car", 2: "Truck", 3: "Bus", 4: "Cyclist", 5: "Pedestrian"}
WEIGHT = {1: 1.0, 2: 1.5, 3: 1.5, 4: 3.0, 5: 3.0}


def slices_of(seq, i):
    """Tên các lát mà hộp nhãn thứ i thuộc về."""
    labels = seq["labels"]
    frame, track, cls = (int(labels[k][i]) for k in ("frame", "id", "cls"))
    points, dist = seq["support"][("label", frame, track)]
    # cùng cửa sổ near_gap của evalkit: frame g-2 … g+1 quanh khoảng đứt g
    near = any(g - 2 <= frame <= g + 1 for g in seq["gaps"])
    names = [
        "0 | Tổng",
        f"1 | Class {cls} {CLASS_NAME.get(cls, '?')}",
        "2 | Khoảng cách " + ("< 20 m" if dist < 20 else "20–40 m" if dist < 40 else ">= 40 m"),
        "3 | Điểm LiDAR " + ("< 10" if points < 10 else "10–49" if points < 50 else ">= 50"),
        "4 | Frame " + ("00–19" if frame < 20 else "20–39" if frame < 40 else "40–59"),
        "5 | " + ("Gần khoảng đứt" if near else "Xa khoảng đứt"),
    ]
    if points < 8:
        names.append("3 | Điểm LiDAR < 8")
    return names


def count(pack, v1):
    total, hit = Counter(), Counter()
    weight_total = weight_hit = 0.0
    for name in SEQS:
        seq = load_seq(name, pack, v1=v1)
        matched = match_all(seq)["lab_match"] >= 0
        for i, ok in enumerate(matched):
            weight = WEIGHT[int(seq["labels"]["cls"][i])]
            weight_total += weight
            weight_hit += weight * bool(ok)
            for key in slices_of(seq, i):
                total[key] += 1
                hit[key] += int(ok)
    return total, hit, weight_hit, weight_total


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pack", type=Path, default=ROOT / "student_pack")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    total, hit1, weight_hit1, weight_total = count(args.pack, v1=True)
    _, hit2, weight_hit2, _ = count(args.pack, v1=False)

    print("| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Chênh (điểm %) |")
    print("| --- | --- | --- | --- |")
    for key in sorted(total):
        n = total[key]
        r1, r2 = 100 * hit1[key] / n, 100 * hit2[key] / n
        few = " (ít mẫu)" if n < 30 else ""
        print(f"| {key.split(' | ')[1]}{few} | {r1:.1f}% ({hit1[key]}/{n}) | {r2:.1f}% ({hit2[key]}/{n}) | {r2 - r1:+.1f} |")

    w1, w2 = 100 * weight_hit1 / weight_total, 100 * weight_hit2 / weight_total
    print(f"\nRecall có trọng số {WEIGHT}:")
    print(f"v1 {weight_hit1:g}/{weight_total:g} = {w1:.2f}%; v2 {weight_hit2:g}/{weight_total:g} = {w2:.2f}%; chênh {w2 - w1:+.2f} điểm %")


if __name__ == "__main__":
    main()
