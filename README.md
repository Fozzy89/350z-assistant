# 350Z assistant

A local mechanic's assistant for one car: a 2007 Nissan 350Z (Z33, VQ35HR), 5-speed automatic, hard-top coupe, standard brakes, not modified. It runs offline in the Unsloth desktop app with Qwen4-35B-A3B (UD-IQ4_XS), searches the factory service manual before it answers, and names the manual page.

**Private.** `350Z assistant/knowledge` contains text from Nissan's copyrighted service manual. Do not make this repository public.

## What is here

| Folder | Contents |
|---|---|
| `350Z assistant/` | The finished folder to use. Start with `START HERE - setup guide.md`. |
| `settings/` | The final project instructions and chat template. |
| `tools/` | Scripts that build the pack; `tools/sheets/` holds the job, fault-finding and "what if" sheets. |
| `tests/`, `tests_holdout/` | Test questions and chats; `tests_holdout/` is the final exam. |
| `build/research/` | Known issues and part numbers used by the build. |

Not included: the manual PDFs, the model, build output and test logs. The build scripts expect the project at `E:\350zPRO`, with the manual PDFs in `sources/fsm-2007`.

## Test results (December 29, 2026)

| Test | First answer | After "check that against the manual, what did you leave out?" |
|---|---|---|
| Final exam, 44 unseen questions | 0 serious, 4 medium mistakes | 0 serious, 4 medium |
| 176 hard questions about dangerous situations | 5 serious | 3 serious |

Four small corrections were made after the exam and not tested again. Always look up the named manual page before critical work.
