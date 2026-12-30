#!/bin/bash
# Rebuild every generated knowledge file from build/. Optional: another output folder. Run from E:\350zPRO in Git Bash.
set -e
cd /e/350zPRO; export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
R=".venv/Scripts/python.exe -I"; K=${1:-knowledge}; Q=$K/quick-reference
$R tools/build_manual.py build/fsm $K/manual | tail -4
$R tools/build_codes.py build/fsm $Q & $R tools/build_torque_index.py build/fsm $Q $K/manual &
$R tools/build_quickref.py $K/manual $Q & $R tools/build_research.py build/research $Q &
$R tools/build_electrical.py $K/manual $Q & wait
$R tools/build_jobs.py $K/manual $Q
$R tools/link_codes.py $K
$R tools/finish_manual.py $K tools/everyday_words.txt
$R tools/oil_rows.py $K
$R tools/mark_steps.py $K
$R tools/kb_check.py $K | tail -8
