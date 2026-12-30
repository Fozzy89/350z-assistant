#!/bin/bash
# unload = stop the engine, then prove it is gone and the video memory is back before anything else loads
vram(){ powershell -NoProfile -Command "[math]::Round(((Get-Counter '\\GPU Adapter Memory(*)\\Dedicated Usage').CounterSamples | Measure-Object CookedValue -Maximum).Maximum/1MB)" | tr -d '\r'; }
ram(){ powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)" | tr -d '\r'; }
unload(){ [ -n "$1" ] && taskkill //F //PID $1 >/dev/null 2>&1
  for i in $(seq 1 40); do sleep 3; V=$(vram); if [ -z "$(netstat -ano | grep '127.0.0.1:8099 .*LISTENING')" ] && ! tasklist //FI "PID eq ${1:-0}" | grep -q llama-server && [ "$V" -lt 5000 ]; then echo "  unloaded fully: video memory $V MiB used, RAM free $(ram) GB"; return 0; fi; done
  echo "  STOPPED: memory not released (video memory $V MiB)"; exit 1; }
# waits for the 35B test, then tests each rival alone at the same 10 GB limit
cd /e/350zPRO; O=build/model_tests; H=/e/Models/hub
P=".venv/Scripts/python.exe -I tools/run_model_test.py http://127.0.0.1:8099"
until grep -q "lookups, complete" $O/qwen_low_mine.log 2>/dev/null; do sleep 10; done
echo "35B done $(date +%T)"; unload 33744
one(){ N=$1; G=$2; C=$3; export SAMPLE="$4"
  until F=$(ls $H/$G 2>/dev/null) && [ -n "$F" ]; do sleep 10; done
  bash tools/start_model.sh "$(cygpath -w $F)" 8099 $C 14170 > .tmp/srv_$N.log 2>&1 & 
  for i in $(seq 1 150); do curl -s -m 2 http://127.0.0.1:8099/health | grep -q '"ok"' && break; sleep 2; done
  curl -s -m 2 http://127.0.0.1:8099/health | grep -q '"ok"' || { echo "$N did not start, skipped"; unload "$(netstat -ano | grep "127.0.0.1:8099 .*LISTENING" | awk '{print $5}' | head -1)"; return; }
  echo "$N started $(date +%T)"; grep -E "ROCm0 \(AMD|buffer size" .tmp/srv_$N.log | tail -9 | cut -c1-170
  $P $O/${N}_holdout.json low tests_holdout/questions.json > $O/${N}_holdout.log 2>&1
  $P $O/${N}_repairs.json low --chat tests/repairs.json > $O/${N}_repairs.log 2>&1
  $P $O/${N}_mine.json low tests/questions.json > $O/${N}_mine.log 2>&1
  echo "$N done $(date +%T): $(tail -1 $O/${N}_holdout.log) || $(tail -1 $O/${N}_mine.log)"
  W=$(netstat -ano | grep "127.0.0.1:8099 .*LISTENING" | awk '{print $5}' | head -1); echo "  in use before unloading: video memory $(vram) MiB, RAM free $(ram) GB"; unload "$W"; }
one gemma12 "models--unsloth--gemma-4-12b-it-GGUF/snapshots/*/gemma-4-12b-it-UD-Q4_K_XL.gguf" 32768 '{"temperature":1.0,"top_p":0.95,"top_k":64}'
one inkling "models--unsloth--Inkling-2-Mini-GGUF/snapshots/*/Inkling-2-Mini-UD-IQ4_XS.gguf" 65536 '{"temperature":1.0,"top_p":1.0,"top_k":0}'
one gemma26 "models--unsloth--gemma-4-26B-A4B-it-qat-GGUF/snapshots/*/gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf" 65536 '{"temperature":1.0,"top_p":0.95,"top_k":64}'
echo ALL DONE
