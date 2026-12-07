import json,re,csv,os,sys
B=os.path.dirname(os.path.abspath(__file__))
m=json.load(open(f'{B}/grades/blind-mapping.json'))
C=['base','v1','v2']; T=['T1','T2','T3','T4','T5']
rows={c:{} for c in C}; ranks={c:[] for c in C}
for t in T:
    p=f'{B}/grades/{t}.md'
    if not os.path.exists(p): continue
    j=json.loads(re.search(r'```json\n(.*?)```',open(p).read(),re.S).group(1))
    for L,c in m[t].items():
        rows[c][t]=j[L]; ranks[c].append(j['ranking'].index(L)+1)
proc={}
for r in csv.DictReader(open(f'{B}/process.tsv'),delimiter='\t'):
    proc.setdefault(r['cond'],{})[r['task']]=r
keys=['overall','usability','data_points','cited_ratio','url_ratio','primary_ratio','coverage','freshness','counter_evidence','traceability','separation','causal','unknowns','drafting_ready']
out={}
for c in C:
    R=rows[c]; n=len(R); o={'n':n}
    for k in keys: o[k]=round(sum(R[t][k] for t in R)/n,2); o[k+'_by_task']={t:R[t][k] for t in R}
    v={k:sum(R[t]['verified'].get(k,0) for t in R) for k in ['一致','軽微なずれ','不一致','確認不能']}
    o['verified']=v; tot=sum(v.values()); o['match_rate']=round(v['一致']/tot,3) if tot else None
    o['mean_rank']=round(sum(ranks[c])/len(ranks[c]),2); o['firsts']=ranks[c].count(1); o['ranks']=ranks[c]
    P=proc.get(c,{})
    for k in ['searches','tools','sec','ktok']: o[k]=round(sum(float(P[t][k]) for t in P)/len(P),1)
    out[c]=o
json.dump(out,open(f'{B}/summary.json','w'),ensure_ascii=False,indent=1)
for c in C:
    o=out[c]; print(c,{k:o[k] for k in ['n','overall','mean_rank','firsts','ranks','match_rate','verified','counter_evidence','traceability','separation','causal','unknowns','drafting_ready','freshness','usability','url_ratio','primary_ratio','coverage','data_points','searches','sec','ktok']})
    print('   overall by task',o['overall_by_task'])
