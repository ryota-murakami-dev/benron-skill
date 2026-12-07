#!/usr/bin/env python3
"""採点結果を集計して summary.json を作る。

使い方:
  python3 tools/bench/aggregate.py <結果フォルダ>

読むもの: plan.json, grades/<課題>.md（冒頭の json）, grades/blind-mapping.json, process.tsv（任意）
process.tsv の列: task  cond  tools  sec  ktok（実行役ごとの道具の使用回数・所要秒数・トークン数（千））
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = Path(__file__).resolve().parent
VERDICTS = ["一致", "軽微なずれ", "不一致", "確認不能"]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    run = Path(sys.argv[1]).resolve()
    plan = json.loads((run / "plan.json").read_text(encoding="utf-8"))
    ev = json.loads((ROOT / "skills" / plan["skill"] / "evals" / "eval.json").read_text(encoding="utf-8"))
    common = json.loads((BENCH / "common-metrics.json").read_text(encoding="utf-8"))
    metrics = common["metrics"] + ev["metrics"]
    mapping = json.loads((run / "grades" / "blind-mapping.json").read_text(encoding="utf-8"))

    scores = {c: {} for c in plan["conditions"]}
    ranks = {c: {} for c in plan["conditions"]}
    for t, letters in mapping.items():
        p = run / "grades" / f"{t}.md"
        if not p.exists():
            print(f"警告：{p.name} がありません")
            continue
        m = re.search(r"```json\s*\n(.*?)```", p.read_text(encoding="utf-8"), re.S)
        if not m:
            print(f"警告：{p.name} に json がありません")
            continue
        j = json.loads(m.group(1))
        for L, c in letters.items():
            scores[c][t] = j[L]
            if L in j.get("ranking", []):
                ranks[c][t] = j["ranking"].index(L) + 1

    proc = {}
    if (run / "process.tsv").exists():
        with open(run / "process.tsv", encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                proc.setdefault(r["cond"], {})[r["task"]] = r

    out = {"skill": plan["skill"], "run_id": plan["run_id"], "labels": plan["labels"], "conditions": plan["conditions"], "results": {}}
    for c in plan["conditions"]:
        S = scores[c]
        o = {"n": len(S)}
        for mt in metrics:
            k = mt["key"]
            vals = {t: S[t][k] for t in S if isinstance(S[t].get(k), (int, float))}
            o[k] = round(sum(vals.values()) / len(vals), 2) if vals else None
            o[f"{k}_by_task"] = vals
        v = {k: sum(S[t].get("verified", {}).get(k, 0) for t in S) for k in VERDICTS}
        total = sum(v.values())
        o["verified"] = v
        o["match_rate"] = round(v["一致"] / total, 3) if total else None
        o["errors"] = v["不一致"] + v["確認不能"]
        R = ranks[c]
        o["ranks"] = R
        o["mean_rank"] = round(sum(R.values()) / len(R), 2) if R else None
        o["firsts"] = sum(1 for r in R.values() if r == 1)
        P = proc.get(c, {})
        for k in ["tools", "sec", "ktok"]:
            vals = [float(P[t][k]) for t in P if P[t].get(k)]
            o[k] = round(sum(vals) / len(vals), 1) if vals else None
        out["results"][c] = o

    (run / "summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # 画面に表を出す
    conds = plan["conditions"]
    head = "| 指標 | " + " | ".join(plan["labels"][c] for c in conds) + " |"
    print(head)
    print("| --- |" + " ---: |" * len(conds))
    rows = [(m["label"], m["key"]) for m in metrics] + [("原典・入力と一致した割合", "match_rate"), ("誤り＋確認不能（件）", "errors"),
                                                        ("平均順位", "mean_rank"), ("1 位の数", "firsts"), ("所要時間（秒）", "sec")]
    for label, k in rows:
        print(f"| {label} | " + " | ".join("—" if out["results"][c].get(k) is None else str(out["results"][c][k]) for c in conds) + " |")


if __name__ == "__main__":
    main()
