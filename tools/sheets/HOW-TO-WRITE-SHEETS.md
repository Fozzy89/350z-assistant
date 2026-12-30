# How to write sheets for the 350Z knowledge pack

Goal: a small local AI model (Gemma 12B) looks things up in this pack and helps one person repair his own car: a 2007 Nissan 350Z, VQ35HR engine, 6-speed manual or 5-speed automatic, coupe or roadster, standard or Brembo brakes. The model only sees the 5 best-matching blocks of about 500 tokens per search, so each block must stand on its own, in plain words, in working order, and be exactly right. A wrong number can hurt him. Accuracy matters more than speed or quantity.

## Working rules
- Work only inside E:\350zPRO. Never use WSL, never install or download anything, never touch the running Unsloth or llama-server programs, never write in knowledge\, build\, .tmp\next2 or other people's sheet files. Scratch files go in E:\350zPRO\.tmp\<your letter>\.
- Do not start other agents. Do not use the web unless your task says so.
- Save each sheet file as soon as it is written and checked, then go to the next one. If you are cut off, finished sheets must already be on disk.
- Use the Bash tool from /e/350zPRO.

## Reading the manual (your only source of facts)
- Print pages compactly: `bash .tmp/pgs.sh EM-34 EM-35 EM-36` (many pages at once; ask for up to about 12 at a time, output over 30,000 characters is cut).
- Find where something is: `grep -rl "word" knowledge/manual | head`, or look in `knowledge/manual/<section>/` file names (the number is the first page), or `.venv/Scripts/python.exe -I .tmp/find.py "search words"`.
- Read the real pages before writing. Also follow the "Refer to XX-nn" cross references that matter for the job (torques are often on another page). Never write a number from memory.
- `knowledge/quick-reference/` has torque tables, codes, fuses, known issues and part numbers; useful to find things, but cite the manual page.
- Pages for other engines or years do not exist here; if the manual does not cover something, say so in the sheet in a short line instead of filling the gap.

## File format (one plain text file per sheet, UTF-8)
Folder: `tools/sheets/jobs/` for repairs, `tools/sheets/faults/` for fault finding, `tools/sheets/whatif/` for "what if it goes wrong". File name: `NNN Short name.txt` with your own number range. Look at 3 finished examples first: `tools/sheets/jobs/001 Clutch.txt`, `010 Front control arms.txt` (or the file with that name), `011 Alternator.txt`.
```
=== Short name | Full title in plain words, with the factory name in brackets | everyday words he would type, comma separated (4 to 8)
--- stage title
Parts: what to buy, what is always new [XX-nn]
1. First step [XX-nn]
2. Next step, with torque exactly as printed: 45.0 N·m (4.6 kg-m, 33 ft-lb) [XX-nn]
--- next stage title
...
```
- A short job is one stage. Long jobs: several stages (typical: plan and parts / removal / installation and torques / checks before the first start). Each stage becomes one block and must be under 490 tokens (roughly 1,700 characters). Split rather than squeeze.
- Everything drained, unplugged or loosened in the removal must come back in the installation or checks, with its torque. This is the most important purpose of the sheets: the model forgets refit torques, coolant refills, connectors and safety checks that sit on other pages.
- `{LUG}` on a line expands to the wheel nut line with its page.
- Every line with a number needs the page(s) it comes from in square brackets, on that same line. Copy numbers exactly as printed, N·m first; say "inch-pounds" when the value is in in-lb and small. If two pages disagree, give both with pages.
- Name the fastener exactly (which bolt, which end). Say "always new" for parts the manual marks as replace after every disassembly.
- For general workshop knowledge that is not in the manual, end the line with "(general advice, not from the manual)". Keep these few, correct, safe and useful. No made-up numbers in them.
- Say plainly when a step differs: manual/automatic, coupe/roadster, standard/Brembo.
- Warnings go right before the step they belong to. Airbag work: battery off and wait the time the manual gives.
- Plain words first, factory word in brackets once. No "refer to picture" without saying which page has it.
- If the manual only covers part of a job (for example it replaces a whole assembly), say so.

## Check each file before moving on
`.venv/Scripts/python.exe -I tools/build_jobs.py knowledge/manual --check "tools/sheets/jobs/NNN Short name.txt"`
It reports numbers that are not on the cited pages, numbers without a page, and blocks that are too long. Fix until it says "0 to check". The checker cannot see whether a number belongs to the right bolt: after each file, read it once more against the pages line by line for the right fastener, end of the car, order and left-out steps.

## Your report at the end (short)
Files written, anything the manual contradicts itself on, anything asked for that the manual does not cover, anything you are not sure about.

## Lessons from the first tests with Gemma (please follow)
- Limits: put the limit first and name it: "replace when down to 1.5 mm (0.059 in); a new one is 3.2 mm (0.126 in)". When the new value came first, Gemma gave it as the minimum.
- One action per bolt group: "remove the stay (one bolt), then remove the two alternator mounting bolts", not "remove the stay and the mounting bolts": Gemma dropped the second half.
- The title of the first stage and the last stage should say what they are in searchable words ("removal", "installation and torques", "checks before the first start").
