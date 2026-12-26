# -*- coding: utf-8 -*-
"""月度费用汇总（教学演示脚本）"""
import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent


def load():
    with open(BASE / "费用明细.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def summarize(rows, key):
    out = defaultdict(float)
    for r in rows:
        out[r[key]] += float(r["金额"])
    return out


def main():
    rows = load()
    print(f"读取明细 {len(rows)} 条")
    for title, key in (("按部门汇总", "部门"), ("按科目汇总", "科目")):
        print(f"\n{title}")
        for k, v in sorted(summarize(rows, key).items(), key=lambda x: -x[1]):
            print(f"  {k:<6}{v:>12,.2f}")
    total = sum(float(r["金额"]) for r in rows)
    print(f"\n合计 {total:,.2f} 元")


if __name__ == "__main__":
    main()