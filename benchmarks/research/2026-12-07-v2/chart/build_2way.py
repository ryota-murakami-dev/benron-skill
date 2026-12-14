import json,os
H=os.path.dirname(os.path.abspath(__file__))
S=json.load(open(os.path.join(H,'..','summary.json')))
b,o,n=S['base'],S['v1'],S['v2']
def tot(d,k): return d['verified'][k]
panels=[
 ("総合点","10点満点","high",[b['overall'],o['overall'],n['overall']],10,"{:.1f}"),
 ("1位になった課題数","5課題中","high",[b['firsts'],o['firsts'],n['firsts']],5,"{:.0f}"),
 ("原典と一致した割合","照合した数値主張のうち","high",[b['match_rate']*100,o['match_rate']*100,n['match_rate']*100],100,"{:.0f}%"),
 ("誤り＋確認不能","照合した数値主張の件数（5課題合計）","low",[tot(d,'不一致')+tot(d,'確認不能') for d in (b,o,n)],6,"{:.0f}件"),
 ("反証・既存施策","5種類のうち出典付きで扱った数","high",[b['counter_evidence'],o['counter_evidence'],n['counter_evidence']],5,"{:.1f}"),
 ("事実と推論の分離","2点満点","high",[b['separation'],o['separation'],n['separation']],2,"{:.1f}"),
 ("相関と因果・原因の整理","2点満点","high",[b['causal'],o['causal'],n['causal']],2,"{:.1f}"),
 ("分かっていないことの明示","2点満点","high",[b['unknowns'],o['unknowns'],n['unknowns']],2,"{:.1f}"),
 ("扱ったデータの種類","9種類のうち","high",[b['coverage'],o['coverage'],n['coverage']],9,"{:.1f}"),
 ("引用の粒度","2点満点（2＝ページ・表番号まで）","high",[b['traceability'],o['traceability'],n['traceability']],2,"{:.1f}"),
 ("鮮度","2点満点（最新の公表値・制度状況）","high",[b['freshness'],o['freshness'],n['freshness']],2,"{:.1f}"),
 ("所要時間","1課題あたり平均","low",[b['sec'],o['sec'],n['sec']],260,"{:.0f}秒"),
]
panels=[(t,sub,d,[v[0],v[2]],mx,f) for t,sub,d,v,mx,f in panels]
# 2 条件だけの比較では、課題ごとの順位をスキルなしとスキルありの間で比べ直す
wins=sum(1 for rb,rn in zip(b['ranks'],n['ranks']) if rn<rb)
panels[1]=("勝った課題数","5課題中（スキルなしとの比較）","high",[len(b['ranks'])-wins,wins],5,"{:.0f}")
NAMES=["スキルなし","スキルあり"]; CLS=["base","v2"]
def panel(t,sub,d,vals,mx,fmt):
    Hh=140
    bars="".join(f'<div class="col"><div class="val">{fmt.format(v)}</div><div class="bar {c}" style="height:{max(2,v/mx*Hh):.1f}px"></div><div class="lab">{nm}</div></div>' for v,c,nm in zip(vals,CLS,NAMES))
    r=[round(v,3) for v in vals]
    best=max(r) if d=="high" else min(r)
    winners=[NAMES[i] for i,v in enumerate(r) if v==best]
    if len(winners)==2: verdict='<span class="v n">差なし</span>'
    else: verdict=f'<span class="v">{"・".join(winners)}が最良</span>'
    grid="".join(f'<div class="gl" style="bottom:{Hh*i/4+28:.1f}px"></div>' for i in range(5))
    tag="高いほど良い" if d=="high" else "低いほど良い"
    return f'<div class="panel"><div class="pt">{t}</div><div class="ps">{sub}・{tag}</div><div class="plot">{grid}<div class="bars">{bars}</div></div>{verdict}</div>'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
.viz-root{{--surface-1:#fff;--text-primary:#191919;--text-secondary:#666;--grid:#e6e6e6;--series-1:#257de0;--series-2:#f47230;--series-3:#00b894}}
body{{margin:0;font-family:"IPAPGothic","IPAGothic",sans-serif;background:var(--surface-1);color:var(--text-primary)}}
.wrap{{width:1600px;padding:44px 48px 36px;box-sizing:border-box}}
h1{{margin:0;font-size:44px;font-weight:bold}}
.sub{{margin-top:10px;font-size:21px;color:var(--text-secondary)}}
.head{{display:flex;justify-content:space-between;align-items:flex-end}}
.legend{{display:flex;gap:24px;font-size:20px;padding-bottom:4px}}
.legend span{{display:flex;align-items:center;gap:9px}}
.sw{{width:22px;height:22px;border-radius:4px;display:inline-block}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px 24px;margin-top:30px}}
.panel{{border:1px solid #ececec;border-radius:12px;padding:16px 18px 14px}}
.pt{{font-size:22px;font-weight:bold}}
.ps{{font-size:14px;color:var(--text-secondary);margin-top:5px;height:18px;white-space:nowrap;overflow:hidden}}
.plot{{position:relative;height:222px;margin-top:4px}}
.gl{{position:absolute;left:0;right:0;border-top:1px solid var(--grid)}}
.bars{{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center;gap:12px;align-items:flex-end}}
.col{{display:flex;flex-direction:column;align-items:center;width:96px}}
.val{{font-size:20px;font-weight:bold;margin-bottom:6px}}
.bar{{width:64px;border-radius:4px 4px 0 0}}
.base{{background:var(--series-1)}} .v1{{background:var(--series-2)}} .v2{{background:var(--series-2)}}
.lab{{font-size:14.5px;color:var(--text-secondary);height:28px;line-height:28px;border-top:1.5px solid #bdbdbd;width:100%;text-align:center}}
.v{{display:block;margin-top:9px;font-size:15px;text-align:center;color:var(--text-primary)}} .n{{color:var(--text-secondary)}}
.foot{{margin-top:20px;font-size:15px;color:var(--text-secondary);line-height:1.6}}
</style></head><body class="viz-root"><div class="wrap">
<div class="head"><div><h1>research スキルの効果：スキルあり vs スキルなし</h1>
<div class="sub">同じモデル・同じツールで、スキルの有無だけを変えて比較（5課題の平均・合計）</div></div>
<div class="legend"><span><i class="sw base"></i>スキルなし</span><span><i class="sw v2"></i>スキルあり</span></div></div>
<div class="g">{"".join(panel(*p) for p in panels)}</div>
<div class="foot">課題：若者の投票率／フードロス／SNSと若者のメンタル／日本の不登校／学校給食の無償化。各条件1回ずつ実行し、匿名化した出力を別のAIが原典と照合して採点（旧スキルを含む3条件で採点した結果から、スキルなし・スキルありを抜き出したもの）。<br>
ページを直接開けない環境（検索結果のみ）での測定。小規模な比較のためばらつきは未測定。2026-12-07 実施。</div>
</div></body></html>'''
open(os.path.join(H,'chart-2way.html'),'w').write(html)
