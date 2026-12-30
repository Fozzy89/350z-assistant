#!/bin/bash
# start_model.sh MODEL.gguf PORT CTX MARGIN_MIB [extra args]  - runs the app's own engine, holding MARGIN_MIB of the card free (24411 - margin = what the model may use)
M="$1"; P=$2; C=$3; F=$4; shift 4
export TEMP='E:\350zPRO\.tmp' TMP='E:\350zPRO\.tmp'
exec /e/.unsloth/llama.cpp/build/bin/Release/llama-server.exe -m "$M" --host 127.0.0.1 --port $P -c $C -np 1 --fit on --fit-target $F --fit-ctx $C --jinja --no-webui -lv 4 "$@"
