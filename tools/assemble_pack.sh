#!/bin/bash
# assemble_pack.sh PACK_SUFFIX INSTRUCTIONS TEMPLATE : puts the folder for the friend together in pack/350Z assistant (only ever replaces that folder)
# example: bash tools/assemble_pack.sh _z .tmp/instr_q28.txt .tmp/think_qwen2.jinja
set -e; cd /e/350zPRO; K=build/kb_car$1; O="pack/350Z assistant"; [ -d "$K/manual" ] && [ -f "$2" ] && [ -f "$3" ]
rm -rf "$O"; mkdir -p "$O"; cp -r "$K" "$O/knowledge"; cp "$2" "$O/Project instructions.txt"; cp "$3" "$O/Chat template.txt"; cp tools/build_guide.md "$O/START HERE - setup guide.md"
echo "files: $(find "$O/knowledge" -type f | wc -l) of $(find "$K" -type f | wc -l), $(du -sh "$O" | cut -f1)"; grep -rliE "E:.350zPRO" "$O" || echo "no private paths or names"
