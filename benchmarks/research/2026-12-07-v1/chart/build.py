panels=[
 ("総合点","10点満点","高いほど良い",6.75,8.00,10,"{:.2f}"),
 ("原典と一致した割合","照合した数値主張のうち","高いほど良い",70,83,100,"{:.0f}%"),
 ("誤り＋確認不能","照合した数値主張の件数（4課題合計）","低いほど良い",6,2,8,"{:.0f}件"),
 ("URL付きのデータ","数値データのうち","高いほど良い",61,97,100,"{:.0f}%"),
 ("透明性","3点満点（調査年・限界・未発見の明記）","高いほど良い",2.0,3.0,3,"{:.1f}"),
 ("鮮度","2点満点（最新の公表値を使ったか）","高いほど良い",2.0,1.5,2,"{:.1f}"),
 ("検索回数","1課題あたり平均","作業量",7.5,13.5,16,"{:.1f}回"),
 ("所要時間","1課題あたり平均","低いほど良い",74,151,180,"{:.0f}秒"),
]
def panel(t,sub,better,b,s,mx,fmt):
    H=150
    def bar(v,cls,name):
        h=max(2,v/mx*H)
        return f'''<div class="col"><div class="val">{fmt.format(v)}</div>
        <div class="bar {cls}" style="height:{h:.1f}px"></div><div class="lab">{name}</div></div>'''
    if better=="作業量": verdict='<span class="v n">参考：多いほど丁寧に探している</span>'
    else:
        good = s>b if better=="高いほど良い" else s<b
        verdict = '<span class="v g">▲ スキルありが良い</span>' if good else '<span class="v w">▼ スキルなしが良い</span>'
    grid="".join(f'<div class="gl" style="bottom:{H*i/4+28:.1f}px"></div>' for i in range(5))
    return f'''<div class="panel"><div class="pt">{t}</div><div class="ps">{sub}・{better}</div>
      <div class="plot">{grid}<div class="bars">{bar(b,"base","スキルなし")}{bar(s,"skill","スキルあり")}</div></div>{verdict}</div>'''
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
.viz-root{{--surface-1:#fff;--text-primary:#191919;--text-secondary:#666;--grid:#e6e6e6;--series-1:#257de0;--series-2:#f47230}}
body{{margin:0;font-family:"IPAPGothic","IPAGothic",sans-serif;background:var(--surface-1);color:var(--text-primary)}}
.wrap{{width:1600px;padding:44px 48px 36px;box-sizing:border-box}}
h1{{margin:0;font-size:44px;font-weight:bold;letter-spacing:.5px}}
.sub{{margin-top:10px;font-size:22px;color:var(--text-secondary)}}
.head{{display:flex;justify-content:space-between;align-items:flex-end}}
.legend{{display:flex;gap:28px;font-size:20px;padding-bottom:4px}}
.legend span{{display:flex;align-items:center;gap:10px}}
.sw{{width:22px;height:22px;border-radius:4px;display:inline-block}}
.g8{{display:grid;grid-template-columns:repeat(4,1fr);gap:26px 28px;margin-top:34px}}
.panel{{border:1px solid #ececec;border-radius:12px;padding:18px 20px 16px}}
.pt{{font-size:23px;font-weight:bold}}
.ps{{font-size:14.5px;color:var(--text-secondary);margin-top:6px;height:18px;white-space:nowrap}}
.plot{{position:relative;height:236px;margin-top:6px}}
.gl{{position:absolute;left:0;right:0;border-top:1px solid var(--grid)}}
.bars{{position:absolute;left:0;right:0;bottom:0;display:flex;justify-content:center;gap:34px;align-items:flex-end}}
.col{{display:flex;flex-direction:column;align-items:center;width:96px}}
.val{{font-size:22px;font-weight:bold;margin-bottom:6px}}
.bar{{width:76px;border-radius:4px 4px 0 0}}
.base{{background:var(--series-1)}} .skill{{background:var(--series-2)}}
.lab{{font-size:15px;color:var(--text-secondary);height:28px;line-height:28px;border-top:1.5px solid #bdbdbd;width:100%;text-align:center}}
.v{{display:block;margin-top:10px;font-size:15px;text-align:center}}
.g,.w{{color:var(--text-primary)}} .n{{color:var(--text-secondary)}}
.foot{{margin-top:22px;font-size:15px;color:var(--text-secondary);line-height:1.6}}
</style></head><body class="viz-root"><div class="wrap">
<div class="head"><div><h1>benron-research スキルの効果</h1>
<div class="sub">同じモデル・同じツールで、スキルを読ませた場合と読ませない場合を比較（4課題の平均・合計）</div></div>
<div class="legend"><span><i class="sw base"></i>スキルなし</span><span><i class="sw skill"></i>スキルあり</span></div></div>
<div class="g8">{"".join(panel(*p) for p in panels)}</div>
<div class="foot">課題：若者の投票率／フードロス／SNSと若者のメンタル／日本の不登校。各条件1回ずつ実行し、匿名化した出力を別のAIが原典と照合して採点。<br>
総合点はスキルありが4課題すべてで上回った。ページを直接開けない環境（検索結果のみ）での測定で、小規模な比較のためばらつきは未測定。2026-12-07 実施。</div>
</div></body></html>'''
open('chart.html','w').write(html)
