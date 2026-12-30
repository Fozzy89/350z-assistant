# 350Z assistant

**[1. Set up](#1-set-up)** (once) · **[2. Use it](#2-use-it)** · **[3. Fix a problem](#3-fix-a-problem)**

You need about 45 GB free on your SSD.

## 1. Set up

**A. Install**
1. Unzip this folder where it can stay. Don't move or rename it later.
2. Install the **Unsloth** desktop app from unsloth.ai.
3. In **Model hub**, search `unsloth/Qwen4-35B-A3B-GGUF` and download **UD-IQ4_XS** (32 GB).

**B. Make the project**
1. Next to **Projects**, click **+** and name it `350Z`.
2. Under **Source folders**, add the `knowledge` folder. Click **Create project**.
3. In the project's **Settings**, paste all of `Project instructions.txt` into **Instructions**.
4. Wait until **Sources** has read all 1,998 files. This can take 30 minutes and make the PC loud.

**C. Set up the model**
1. In the project, click **Select model**, then the **gear** next to Qwen4-35B-A3B.
2. Wait until numbers show next to **GPU**. Turn on **Advanced settings** and enter:

| Setting | Value |
|---|---|
| Context | `98304` |
| Vision | off |
| Reasoning Budget | `2500` |
| Reasoning Budget Message | `... I have checked enough. Now I write the complete answer from the passages I found.` |

3. At **Chat Template**, click **Edit**, replace everything with `Chat template.txt`, and click **Save**.
4. Check that **Context** still says 98,304. Tick **Always load with these settings**, then click **Save** and **Load model**.

**D. Set the switches at the message box** (after the model has loaded)
- **Search**: off
- **Tools**: off
- Click the model's name: **Preserve thinking** on, **Effort** on High

**E. Test it.** In the 350Z project, ask *How tight do the lug nuts go?* It should say **108 N·m (80 ft-lb) [WT-39]**.

## 2. Use it

- **One chat per job.** For big jobs, say *walk me through it step by step*.
- **Be exact:** "front left caliper bracket bolt", not "caliper bolt".
- **Before anything big or risky, send:** *check that against the manual, what did you leave out?*
- **Look up the page it names** (like [WT-39]) before critical work: brakes, steering, suspension, fuel, airbags, inside the engine.
- **If the car or the manual says something else, trust them,** not the assistant.

It knows your car as an unmodified automatic coupe with standard brakes. Tell it if something is different.

### Never do these, even if it says you can

- Start an engine that knocks or ran without oil.
- Open the fuel system or test injectors near a flame or spark. Keep an extinguisher ready.
- Drive with a dead cylinder or a flashing engine light.
- Turn the engine by hand with a timing chain off.
- Take out a spark plug before cleaning dirt or dropped parts out of its hole.

### How far to trust it

It is good at torque numbers and weaker at long step-by-step jobs, where it can skip a step. In the final test it made no dangerous mistake in 44 questions, and 4 answers had a smaller one. On hard questions about dangerous situations, about 1 answer in 35 was dangerously wrong.

## 3. Fix a problem

| Problem | Fix |
|---|---|
| Slow, or out of memory | Close games and browsers. Then set **VRAM Budget** to 80% and reload the model. Last, set **Context** to 65536. |
| No page numbers like [WT-39] | Use a chat inside the 350Z project. **Chat Template** must say **Custom**. |
| Quotes websites | Turn **Search** off. |
| Blank or cut-off answer | Click the round retry arrow under it. |

The manual is Nissan's copyright. Please keep this folder to yourself.
