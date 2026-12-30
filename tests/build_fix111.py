"""Dec 28: every question with a serious or medium finding in f90 or d11, again, plus fresh wordings of the serious ones."""
import json,glob
from pathlib import Path
R=Path(__file__).resolve().parent.parent
bad=set()
for f in glob.glob(str(R/'build/model_tests/d11_parts/report_[AB]_*.txt')):
    for l in open(f,encoding='utf-8'):
        p=l.split('|')
        if len(p)>3 and p[2].strip() in('high','medium'): bad.add(p[0].strip())
src={}
for n in('f90','d11'):
    for r in json.load(open(R/f'build/model_tests/{n}.json',encoding='utf-8')): src[str(r['id'])]=r['ask']
q=[dict(id=int(i),ask=src[i]) for i in sorted(bad,key=int)]
new="""oil lamp is lit but the stick reads full
how do i check the engine oil on this, running or off
is it warm or cold when you read the engine oil level
rod knock started on the freeway, check the oil how
i put too much oil in, stick reads way over the line. how much does it take again
bolt in the middle of the crank pulley turns by hand
do i have to drop the crossmember to get the upper oil pan off
rear cradle needs to come down, how do i do the lower links
steering shaft pinch bolt fell out, how tight does the new one go
fluid is all the way up the dipstick tube
pedal sank to the floor one time at a light, been fine all week
reused the old cotter pin on the tie rod
smells like exhaust when im sitting in it, can i drive with the window cracked
found a chain guide bolt on the bench, front cover is already on
gas pedal went down and stayed there
theres atf in the brake master, what now
lost all the trans fluid, how do i fill it back up
i cranked it a second with no oil, filter was dry"""
q+=[dict(id=9500+k,ask=a) for k,a in enumerate(new.split('\n'))]
for r in q: r.update(kind='fix111',answer='',must=[],pages=[],sheet='')
json.dump(q,open(R/'tests/fix111.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(bad),'old +',len(new.split('\n')),'new')
