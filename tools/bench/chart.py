#!/usr/bin/env python3
"""summary.json から比較グラフの HTML を作る。画像にするには shot.js を使う。

使い方:
  python3 tools/bench/chart.py <結果フォルダ>
  node tools/bench/shot.js <結果フォルダ>/chart.html <結果フォルダ>/summary.png

グラフに出す指標: 総合点・1 位の数・一致した割合・誤り＋確認不能・eval.json で chart が true の指標・所要時間
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = Path(__file__).resolve().parent
COLORS = ["#257de0", "#f47230", "#00b894", "#6c5ce7"]  # 条件の順に使う（直接ラベルを必ず付ける）
PLOT_H = 140


def panels(summary, ev, common):
    R, conds = summary["results"], summary["conditions"]
    n_tasks = max(r["n"] for r in R.values())

    def vals(k):
        return [R[c].get(k) for c in conds]

    ps = [
        ("総合点", f"{common['metrics'][0]['max']}点満点", "high", vals("overall"), common["metrics"][0]["max"], "{:.1f}"),
        ("1位になった課題数", f"{n_tasks}課題中", "high", vals("firsts"), n_tasks, "{:.0f}"),
    ]
    if any(v is not None for v in vals("match_rate")):
        src = "原典" if ev.get("check", "web") == "web" else "入力資料"
        ps.append((f"{src}と一致した割合", "照合した記述のうち", "high", [None if v is None else v * 100 for v in vals("match_rate")], 100, "{:.0f}%"))
        ps.append(("誤り＋確認不能", "照合した記述の件数（合計）", "low", vals("errors"), max(max(vals("errors")), 1) * 1.2, "{:.0f}件"))
    for m in ev["metrics"]:
        if m.get("chart"):
            unit = "{:.0f}%" if m["max"] == 1 else "{:.1f}"
            v = [None if x is None else x * 100 for x in vals(m["key"])] if m["max"] == 1 else vals(m["key"])
            sub = "割合" if m["max"] == 1 else ("件数" if m["direction"] == "low" else f"{m['max']}点満点")
            ps.append((m["label"], sub, m["direction"], v, 100 if m["max"] == 1 else m["max"], unit))
    if any(v is not None for v in vals("sec")):
        ps.append(("所要時間", "1課題あたり平均", "low", vals("sec"), max(v for v in vals("sec") if v is not None) * 1.15, "{:.0f}秒"))
    return ps


def panel(title, sub, direction, values, mx, fmt, names):
    bars = ""
    for i, (v, nm) in enumerate(zip(values, names)):
        h = 2 if v is None else max(2, v / mx * PLOT_H)
        label = "—" if v is None else fmt.format(v)
        bars += (f'<div class="col"><div class="val">{label}</div>'
                 f'<div class="bar" style="height:{h:.1f}px;background:{COLORS[i % len(COLORS)]}"></div>'
                 f'<div class="lab">{html.escape(nm)}</div></div>')
    real = [round(v, 3) for v in values if v is not None]
    verdict = ""
    if real:
        best = max(real) if direction == "high" else min(real)
        winners = [names[i] for i, v in enumerate(values) if v is not None and round(v, 3) == best]
        verdict = '<span class="v n">差なし</span>' if len(winners) == len(names) else f'<span class="v">{html.escape("・".join(winners))}が最良</span>'
    grid = "".join(f'<div class="gl" style="bottom:{PLOT_H * i / 4 + 28:.1f}px"></div>' for i in range(5))
    tag = "高いほど良い" if direction == "high" else "低いほど良い"
    return (f'<div class="panel"><div class="pt">{html.escape(title)}</div><div class="ps">{html.escape(sub)}・{tag}</div>'
            f'<div class="plot">{grid}<div class="bars">{bars}</div></div>{verdict}</div>')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    run = Path(sys.argv[1]).resolve()
    summary = json.loads((run / "summary.json").read_text(encoding="utf-8"))
    plan = json.loads((run / "plan.json").read_text(encoding="utf-8"))
    ev = json.loads((ROOT / "skills" / summary["skill"] / "evals" / "eval.json").read_text(encoding="utf-8"))
    common = json.loads((BENCH / "common-metrics.json").read_text(encoding="utf-8"))
    names = [summary["labels"][c] for c in summary["conditions"]]
    legend = "".join(f'<span><i class="sw" style="background:{COLORS[i % len(COLORS)]}"></i>{html.escape(n)}</span>' for i, n in enumerate(names))
    body = "".join(panel(*p, names) for p in panels(summary, ev, common))
    tasks = "／".join(t.get("aim", t["id"]) for t in plan["tasks"])
    width = max(1600, 360 * len(names) + 400)
    page = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0;font-family:"IPAPGothic","IPAGothic","Noto Sans CJK JP",sans-serif;background:#fff;color:#191919}}
.wrap{{width:{width}px;padding:44px 48px 36px;box-sizing:border-box}}
h1{{margin:0;font-size:44px}} .sub{{margin-top:10px;font-size:21px;color:#666}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;gap:24px}}
.legend{{display:flex;gap:24px;font-size:20px;padding-bottom:4px;flex-wrap:wrap}} .legend span{{display:flex;align-items:center;gap:9px}}
.sw{{width:22px;height:22px;border-radius:4px;display:inline-block}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px 24px;margin-top:30px}}
.panel{{border:1px solid #ececec;border-radius:12px;padding:16px 18px 14px}}
.pt{{font-size:22px;font-weight:bold}} .ps{{font-size:14px;color:#666;margin-top:5px;height:18px;white-space:nowrap;overflow:hidden}}
.plot{{position:relative;height:222px;margin-top:4px}} .gl{{position:absolute;left:0;right:0;border-top:1px solid #e6e6e6}}
.bars{{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center;gap:12px;align-items:flex-end}}
.col{{display:flex;flex-direction:column;align-items:center;width:96px}} .val{{font-size:20px;font-weight:bold;margin-bottom:6px}}
.bar{{width:64px;border-radius:4px 4px 0 0}}
.lab{{font-size:14px;color:#666;height:28px;line-height:28px;border-top:1.5px solid #bdbdbd;width:100%;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.v{{display:block;margin-top:9px;font-size:15px;text-align:center}} .n{{color:#666}}
.foot{{margin-top:20px;font-size:15px;color:#666;line-height:1.6}}
</style></head><body><div class="wrap">
<div class="head"><div><h1>{html.escape(summary["skill"])} スキルのベンチマーク</h1>
<div class="sub">同じモデル・同じツールで条件だけを変えて比較（{len(plan["tasks"])}課題の平均・合計、深さ：{plan["depth"]}）</div></div>
<div class="legend">{legend}</div></div>
<div class="g">{body}</div>
<div class="foot">課題：{html.escape(tasks)}。各条件 1 回ずつ実行し、匿名化した出力を別の AI が照合・採点。<br>
小規模な比較のためばらつきは未測定。{plan["date"]} 実施。</div>
</div></body></html>'''
    (run / "chart.html").write_text(page, encoding="utf-8")
    print(run / "chart.html")


if __name__ == "__main__":
    main()
