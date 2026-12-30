#!/bin/bash
# Full pack, sheet check against the full manual, then the pack for his car and its search index. Run from E:\350zPRO in Git Bash. Ends with an error if any sheet is not clean.
C=build/kb_car$1; D=build/search_car$1   # optional suffix, to build beside a pack in use
set -e; cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
bash tools/build_all.sh build/kb_full > .tmp/build_full.log 2>&1 || { tail -20 .tmp/build_full.log; exit 1; }
R=$(.venv/Scripts/python.exe -I tools/build_jobs.py build/kb_full/manual --check tools/sheets/*/*.txt | grep -v "^ok"); echo "$R"; echo "$R" | grep -q " 0 to check" || { echo "SHEETS NOT CLEAN"; exit 1; }
rm -rf $C; cp -r build/kb_full $C; mkdir -p $D; [ -f $D/emb.npz ] || cp build/search_car/emb.npz $D/; .venv/Scripts/python.exe -I tools/his_car.py $C
SIM_KB=$C SIM_DB=$D SIM_PROCS=${SIM_PROCS:-6} .venv/Scripts/python.exe -I tools/search_sim.py index | tail -1
