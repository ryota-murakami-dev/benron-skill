import re,sys,glob,os,json
from urllib.parse import urlparse
PRIMARY=re.compile(r'(\.go\.jp|\.lg\.jp|\.ac\.jp|\.gov(\.|$)|oecd\.org|who\.int|un\.org|unicef\.org|worldbank\.org|unesco\.org|fao\.org|unep\.org|ilo\.org|ndl\.go\.jp|jstage\.jst\.go\.jp|cir\.nii\.ac\.jp|doi\.org|nih\.gov|ncbi\.nlm|thelancet|jamanetwork|nature\.com|sciencedirect|springer|wiley|bmj\.com|nhs\.uk|\.edu$|pewresearch)')
rows=[]
for f in sorted(glob.glob(os.path.join(sys.argv[1],'*.md'))):
    s=open(f).read()
    urls=set(u.rstrip(').,）」') for u in re.findall(r'https?://[^\s)\]>"」）]+',s))
    doms={urlparse(u).netloc.lower() for u in urls}
    prim={d for d in doms if PRIMARY.search(d)}
    nums=re.findall(r'\d[\d,.]*\s*(?:%|％|万|億|人|件|トン|t)',s)
    rows.append(dict(file=os.path.basename(f),chars=len(s),urls=len(urls),domains=len(doms),primary_domains=len(prim),
      primary_url_share=round(sum(1 for u in urls if PRIMARY.search(urlparse(u).netloc.lower()))/max(len(urls),1),2),
      numeric_figures=len(nums),youkakunin=s.count('要確認'),not_found_section=int('見つからなかった' in s)))
for r in rows: print(json.dumps(r,ensure_ascii=False))
