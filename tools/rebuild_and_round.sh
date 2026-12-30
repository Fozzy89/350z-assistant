#!/bin/bash
# rebuild_and_round.sh NAME INSTRUCTIONS SEED : rebuild knowledge + index, then every test set. PRESERVE=on in front = the app's "Preserve thinking" switch.
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
bash tools/build_all.sh > .tmp/build.log 2>&1 || { echo "BUILD FAILED, see .tmp/build.log"; tail -5 .tmp/build.log; exit 1; }
grep -i "to check" .tmp/build.log | tail -3
SIM_PROCS=6 .venv/Scripts/python.exe -I tools/search_sim.py index | tail -1
bash tools/night_round.sh "$1" "$2" "$3"
