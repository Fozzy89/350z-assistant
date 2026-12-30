"""oil_rows.py <knowledge>: the exploded views mark some bolts with an oil can (GI-11: engine oil); the page text lost that mark.
Checked by eye on the pictures of EM-17, 20, 22, 26, 40, 53, 72, 90, 94, 107, LU-10, CO-23, CO-28, EM-31, 34, 101, PS-17, RFD-19, RAX-6, BR-27, 40, AT-235, 242 (Dec 29, 2026). Head bolts, lower block bolts and rod bolts have it in their written steps already."""
import re,sys
from pathlib import Path
O="ENGINE OIL on thread and under the head before tightening (oil symbol in the picture)"
n={}
def sub(pat,rep,t,k):
    t,c=re.subn(pat,rep,t,flags=re.M); n[k]=n.get(k,0)+c; return t
for f in Path(sys.argv[1]).rglob("*.md"):
    if not re.match(r"(EM-053|EM-107|EM-044|EM-53|EM-107|07 |08 |10 )",f.name): continue
    t=s=f.read_text(encoding="utf-8")
    t=sub(r"^(\| Camshaft sprocket \((?:EXH|INT)\)[^|\n]*bolt[^|\n]*\|[^|\n]*103 N·m[^|\n]*\|)\s*\|$",rf"\1 {O} |",t,"sprocket rows")
    t=sub(r"^(\| Bolts securing reinforcement plate[^|\n]*\|[^|\n]*88\.0 N·m[^|\n]*\|)\s*\|$",rf"\1 {O}; the flywheel bolts (M/T) do not have it |",t,"drive plate rows")
    t=sub(r"Crankshaft pulley bolt \(25\) has no value here \(note A\):",f"Crankshaft pulley bolt (25): {O}. It has no value here (note A):",t,"pulley note")
    t=sub(r"^(\s*c\. Tighten crankshaft pulley bolt\.)$",r"\1 (Note: engine oil on its thread and under the head first, oil symbol in the picture EM-53)",t,"pulley step")
    t=sub(r"^(- Crankshaft pulley bolt, two stages:)",r"\1 engine oil on thread and under the head [EM-53],",t,"quick reference")
    t=sub(r"^((?:- )?Camshaft sprocket(?: \(cam gear\)| bolts)[^\n|]*103 N·m \(11 kg-m, 76 ft-lb\))(?=[^\n]*\[EM-53\])",rf"\1, {O}",t,"index sprockets")
    t=sub(r"^((?:- )?(?:Bolts securing reinforcement plate|Flywheel \(6MT\) or drive plate)[^\n|]*88\.0 N·m \(9\.0 kg-m, 65 ft-lb\))(?=[^\n]*\[EM-107\])",rf"\1, drive plate (automatic): {O}",t,"index drive plate")
    if t!=s: f.write_text(t,encoding="utf-8")
print("oil symbol notes:",n)
