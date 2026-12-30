#!/bin/bash
# Unattended: wait for gE, rebuild with the newest sheets, compare thinking levels x instruction versions by how often follow-ups are searched, then every test set with the best.
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'; L=build/model_tests/night.log; exec > $L 2>&1
alive() { powershell.exe -NoProfile -Command "if (Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ? { \$_.CommandLine -like '*run_model_test.py*$1*' }) { exit 0 } else { exit 1 }"; }
while alive gE_; do sleep 10; done
bash tools/build_all.sh > .tmp/build.log 2>&1 || { echo "BUILD FAILED, see .tmp/build.log"; exit 1; }
SIM_PROCS=6 .venv/Scripts/python.exe -I tools/search_sim.py index | tail -1
export SIM_PROCS=1 SIM_THREADS=3 TOPK=5 SAMPLE='{"temperature":1.0,"top_p":0.95,"top_k":64,"seed":12}'
for t in medium high; do for v in a c; do (JOBS=1 INSTR=.tmp/instr_g6$v.txt .venv/Scripts/python.exe -I tools/run_model_test.py http://127.0.0.1:8099 build/model_tests/gT_${v}_$t.json $t --chat .tmp/ab.json > build/model_tests/gT_${v}_$t.log 2>&1) & done; done; wait
.venv/Scripts/python.exe -I - <<'P'
import json,glob
r={}
for f in ['gE_a','gE_b','gE_c']+[f'gT_{v}_{t}' for t in('medium','high') for v in 'ac']:
    try: d=json.load(open(f'build/model_tests/{f}.json',encoding='utf-8'))
    except Exception as e: print(f,'no result',e); continue
    n=[len(t['searches'])>0 for c in d for t in c['turns'][1:]]; s=[t.get('seconds',0) for c in d for t in c['turns']]
    r[f]=sum(n)/max(1,len(n)); print(f,sum(n),'of',len(n),'follow-ups searched; mean seconds',round(sum(s)/max(1,len(s))))
b=max(r,key=r.get); v,t=(b.split('_')[1],'low') if b[1]=='E' else b.split('_')[1:]; print('best',b); open('.tmp/night_best','w').write(f'{v} {t}')
P
read v t < .tmp/night_best; sed "s/json low /json $t /g" tools/night_round.sh > .tmp/night_round_run.sh
bash .tmp/night_round_run.sh gF1 .tmp/instr_g6$v.txt 13
