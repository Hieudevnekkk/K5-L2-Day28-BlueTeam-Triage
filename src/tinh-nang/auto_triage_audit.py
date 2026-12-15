#!/usr/bin/env python3
"""Cong cu nang cao Day 28 (BlueTeam 024): Quet nhanh loi LBL (0 diem, lat yaw, nhay kich thuoc)
va loi hoi quy theo class (Pedestrian) + khoang dut du lieu (PRC) tren student_pack/.

Cach chay (<= 5 dong):
  python src/tinh-nang/auto_triage_audit.py --pack student_pack
"""
import argparse
import math
import sys
import time
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit.core import load_seq, match_all, wrap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", type=Path, default=ROOT / "student_pack")
    args = ap.parse_args()
    t0 = time.perf_counter()

    zero_pts, yaw_flips, size_jumps, gap_cnt = 0, 0, 0, 0
    ped_v1_tp = ped_v2_tp = ped_gt = 0

    for i in range(1, 6):
        sname = f"sequence_0{i}"
        s1 = load_seq(sname, args.pack, v1=True)
        s2 = load_seq(sname, args.pack, v1=False)
        gap_cnt += len(s2["gaps"])
        m1, m2 = match_all(s1, 0.3)["lab_match"], match_all(s2, 0.3)["lab_match"]
        L = s2["labels"]

        by_tid = defaultdict(list)
        for idx in range(len(L["id"])):
            tid, cls, f = int(L["id"][idx]), int(L["cls"][idx]), int(L["frame"][idx])
            by_tid[tid].append(idx)
            if cls == 5:
                ped_gt += 1
                ped_v1_tp += int(m1[idx] >= 0)
                ped_v2_tp += int(m2[idx] >= 0)

        for tid, idxs in by_tid.items():
            zf = [int(L["frame"][k]) for k in idxs if s2["support"].get(("label", int(L["frame"][k]), tid), (99, 0))[0] == 0]
            if len(zf) >= 4:
                zero_pts += 1
            if len(idxs) >= 4:
                yaws = [float(L["box"][k, 6]) for k in idxs]
                med = float(np.median(yaws))
                yaw_flips += sum(1 for y in yaws if abs(wrap(y - med)) > math.radians(135))
            if len(idxs) >= 5:
                ls = [float(L["box"][k, 3]) for k in idxs]
                ws = [float(L["box"][k, 4]) for k in idxs]
                if max(ls) / max(min(ls), 0.1) > 1.25 or max(ws) / max(min(ws), 0.1) > 1.25:
                    size_jumps += 1

    dt = time.perf_counter() - t0
    print(f"[AutoTriageAudit] Hoan tat 5 sequence (300 frame) trong {dt:.2f}s:")
    print(f"  - Hoi quy Pedestrian (MDL): v1={ped_v1_tp}/{ped_gt} ({ped_v1_tp/ped_gt*100:.1f}%) -> v2={ped_v2_tp}/{ped_gt} ({ped_v2_tp/ped_gt*100:.1f}%)")
    print(f"  - Khoang dut du lieu (PRC): {gap_cnt} moc dt >= 1.5s")
    print(f"  - Ung vien sua nhan (LBL): {zero_pts} track 0-diem (>=4f), {yaw_flips} ca lat yaw (>135 deg), {size_jumps} track nhay size (>25%)")


if __name__ == "__main__":
    main()
