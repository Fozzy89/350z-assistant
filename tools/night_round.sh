#!/bin/bash
# night_round.sh NAME INSTR SEED : every question set and every long chat with one set of instructions, app settings. Runs on this PC only.
# Stops itself if video memory or RAM gets tight. Results: build/model_tests/NAME_*.json
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
. <(sed -n '3,7p' tools/queue_rivals.sh)
export SIM_PROCS=1 SIM_THREADS=3 TOPK=5 INSTR=$2 SAMPLE="{\"temperature\":1.0,\"top_p\":0.95,\"top_k\":64,\"seed\":$3}"
P=".venv/Scripts/python.exe -I tools/run_model_test.py http://127.0.0.1:8099"; O=build/model_tests
ok() { local v=$(vram) r=$(ram); if [ "$v" -gt 22500 ] || [ "${r%.*}" -lt 12 ]; then echo "MEMORY HIGH, stopped before the next set: VRAM $v MiB, RAM free $r GB"; exit 1; fi; }
chats() { for c in diag all wide; do ok; JOBS=3 $P $O/$1_c_$c.json low --chat tests/repairs_$c.json > $O/$1_c_$c.log 2>&1; done; }
quest() { for q in retest wide questions; do ok; JOBS=3 $P $O/$1_q_$q.json low tests/$q.json > $O/$1_q_$q.log 2>&1; done; }
chats $1 & quest $1 & wait
echo "$1 finished $(date +%T)"; for f in $O/$1_*.log; do echo "$f: $(tail -n 1 $f | cut -c1-140)"; done
