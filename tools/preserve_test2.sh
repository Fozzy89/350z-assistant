#!/bin/bash
# True comparison of the app's "Preserve thinking" switch, same index, instructions g7, thinking capped by the server. 2 chats x 3 seeds each way, then the four answers that came back empty in gG.
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp' SIM_PROCS=1 SIM_THREADS=3 TOPK=5 JOBS=2 INSTR=.tmp/instr_g7.txt
R=".venv/Scripts/python.exe -I tools/run_model_test.py http://127.0.0.1:8099"
S() { echo "{\"temperature\":1.0,\"top_p\":0.95,\"top_k\":64,\"seed\":$1}"; }
for p in off on; do for n in 31 32 33; do (PRESERVE=$p SAMPLE="$(S $n)" $R build/model_tests/gQ_${p}_$n.json medium --chat .tmp/ab.json > build/model_tests/gQ_${p}_$n.log 2>&1) & done; wait; done
for n in 21 22 23; do (PRESERVE=on SAMPLE="$(S $n)" $R build/model_tests/gQ_r_$n.json medium tests/retest.json 147,202 > /dev/null 2>&1; PRESERVE=on SAMPLE="$(S $n)" $R build/model_tests/gQ_s_$n.json medium tests/questions.json 14 > /dev/null 2>&1) & done; wait
.venv/Scripts/python.exe -I - <<'P'
import json
for p in ('off','on'):
    t=[x for n in (31,32,33) for c in json.load(open(f'build/model_tests/gQ_{p}_{n}.json',encoding='utf-8')) for x in c['turns'][1:]]
    print(p,len(t),'follow-ups: searched',sum(bool(x['searches']) for x in t),'thought',sum(bool(''.join(x['thinking']).strip()) for x in t),'neither',sum(not x['searches'] and not ''.join(x['thinking']).strip() for x in t),'stray',sum(bool(x['stray']) for x in t),'empty',sum(not x['reply'] for x in t))
for k in 'rs':
    for n in (21,22,23):
        for x in json.load(open(f'build/model_tests/gQ_{k}_{n}.json',encoding='utf-8')): print(x['id'],'seed',n,'finish',x['finish'],'reply',len(x['reply']),'thinking',max(map(len,x['thinking'])),'missing',x['missing'])
P
