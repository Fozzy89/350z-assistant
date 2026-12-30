#!/bin/bash
# Waits until no run_model_test.py is running (night_queue done), then tests the app's "Preserve thinking" switch: 2 chats x 3 seeds, same index as gT.
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
busy() { powershell.exe -NoProfile -Command "if (Get-CimInstance Win32_Process | ? { (\$_.Name -eq 'python.exe' -and \$_.CommandLine -like '*run_model_test.py*') -or (\$_.Name -eq 'bash.exe' -and \$_.CommandLine -like '*night_queue.sh*') }) { exit 0 } else { exit 1 }"; }
while busy; do sleep 20; done
curl -s -m 5 http://127.0.0.1:8099/health | grep -q ok || { echo "SERVER DOWN"; exit 1; }
. <(sed -n '3,7p' tools/queue_rivals.sh); echo "VRAM $(vram) MiB, RAM free $(ram) GB"
export SIM_PROCS=1 SIM_THREADS=3 TOPK=5 JOBS=2 PRESERVE=on INSTR=.tmp/instr_g6c.txt
for n in 12 13 14; do (SAMPLE="{\"temperature\":1.0,\"top_p\":0.95,\"top_k\":64,\"seed\":$n}" .venv/Scripts/python.exe -I tools/run_model_test.py http://127.0.0.1:8099 build/model_tests/gP_c_$n.json medium --chat .tmp/ab.json > build/model_tests/gP_c_$n.log 2>&1) & done; wait
.venv/Scripts/python.exe -I - <<'P'
import json
for f in ['gT_c_medium','gP_c_12','gP_c_13','gP_c_14']:
    d=json.load(open(f'build/model_tests/{f}.json',encoding='utf-8')); t=[x for c in d for x in c['turns'][1:]]; a=[x for c in d for x in c['turns']]
    print(f,'follow-ups searched',sum(bool(x['searches']) for x in t),'thought',sum(bool(''.join(x['thinking']).strip()) for x in t),'of',len(t),'| stray',sum(bool(x['stray']) for x in a),'| mean s',round(sum(x['seconds'] for x in a)/len(a)),'| longest context',max(x['context'] for x in a))
P
