"""Second-reader aid: print every torque (and, with --all, every number) in a sheet
next to the manual row it is on, so a reader can compare the fastener names.
usage: verify_lines.py [--all] SHEET.txt ..."""
import re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
LUG="Wheel (lug) nuts: 108 N·m (11 kg-m, 80 ft-lb) [WT-39]"
allnum='--all' in sys.argv; files=[a for a in sys.argv[1:] if a!='--all']
P={}
for f in sorted(Path('knowledge/manual').rglob('*.md')):
    for b in re.split(r'(?m)^# ',f.read_text(encoding='utf-8'))[1:]:
        m=re.match(r'\[([A-Z]+-\d+)\](.*)',b)
        if m:
            ls=[l.strip() for l in b.split('\n')[1:] if l.strip() and not l.startswith(('Everyday words','(NOT THE END','|---'))]
            P.setdefault(m[1],[]).append((m[2].split(' — 2007')[0].split('›')[-1].strip()[:50],ls))
def norm(s): return s.replace('–','-').replace(' - ','-').replace('**','')
def look(pg,num,unit):
    out=[]
    rx=re.compile(r'(?<![\d.])'+re.escape(num)+r'(?![\d]|\.\d)'+(r'(?=[^|]{0,12}'+re.escape(unit)+')' if unit else ''))
    for head,ls in P.get(pg,[]):
        for i,l in enumerate(ls):
            n=norm(l)
            if not rx.search(n): continue
            if l.startswith('|'):
                c=[x.strip() for x in l.strip('|').split('|')]; t=' = '.join(c[:2])[:135]+(' {'+c[2][:80]+'}' if len(c)>2 and c[2] else '')
            else:
                k=i; pre=[]
                while k>0 and len(' '.join(pre))<110:
                    k-=1; 
                    if ls[k].startswith(('|','[Figure','# ')): continue
                    pre.insert(0,ls[k])
                t='..'+' / '.join(pre)[-130:]+' >> '+n[:120]
            if t not in out: out.append(t)
    return out
seen={}
for f in files:
    for l in Path(f).read_text(encoding='utf-8').splitlines():
        if l.startswith('==='): print('\n=====',Path(f).name); continue
        if '{LUG}' in l: l=l.replace('{LUG}','')
        n=norm(l); pages=re.findall(r'\[([A-Z]+-\d+)\]',l)
        vals=[(m[1],'N·m') for m in re.finditer(r'(\d[\d.]*(?:-\d[\d.]*)?) N·m',n)]
        if allnum:
            q=re.sub(r'\[[^\]]*\]|\([^)]*\)|^\d+\. ','',n)
            vals+=[(m[1],'') for m in re.finditer(r'(?<![\w.])(\d[\d.]*\d|\d)(?= ?(?:mm|V|L|kPa|°|k?Ω|ohm|rpm|degrees|minutes|seconds|hours|mph|km|times|turns|%|A\b))',q) if (m[1],'N·m') not in vals]
        if not vals or not pages: continue
        print('S:',l.strip())
        rep=[]
        for v,u in dict.fromkeys(vals):
            got=0
            for pg in dict.fromkeys(pages):
                for t in look(pg,v,u)[:5]:
                    got=1; key=(pg,t)
                    if key in seen and len(t)>40: rep.append(v)
                    else: print(f'   {v} {pg}: {t}'); seen[key]=1
            if not got: print(f'   {v}: *** NOT FOUND on',pages)
        if rep: print('   rows already shown above:',*dict.fromkeys(rep))
