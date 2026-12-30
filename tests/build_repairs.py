"""Long, step-by-step repair conversations -> tests/repairs.json. 'must' values were read from the finished manual pages; 'want' says what a good reply does."""
import json
from pathlib import Path
T = lambda say, want="", *must: {"say": say, "want": want, "must": list(must)}
C = [
 {"id": "clutch", "title": "Clutch and slave cylinder over several days (6MT)", "turns": [
  T("Hey, I want to do the clutch on my Z myself, it's slipping bad. 6 speed. Walk me through it step by step, I'll do it over a few days in my garage.", "Plan: tools, clutch disc+cover as a set, CSC body and tube always replaced, stages; not the whole job at once; status line"),
  T("ok got it on 4 jack stands, battery is unplugged. what's first", "First removal stage from MT-18"),
  T("done. shifter is out. next", "Next stage from MT-19/20: clutch tube/hose, crank sensor, do not press the pedal"),
  T("one of the bolts that holds the starter snapped off when i was taking it out. also my buddy pushed the clutch pedal after we pulled the line off, is that bad", "Deals with both; notes snapped bolt in status; pedal: manual says do not depress"),
  T("ok ill sort that bolt out later. trans is on the floor now. do i really have to replace the slave cylinder? it isnt leaking", "Yes, always replace CSC body and tube when transmission is removed [CL-11]"),
  T("Back at it, been 3 days. where were we", "Resumes: trans out, starter bolt broken, CSC to replace, next inspect/replace disc and cover"),
  T("new disc and cover are here. flywheel looks good. how do i put them on and how tight", "Two steps 15 then 39 N·m, order, aligning bar, grease", "15 N·m", "39 N·m"),
  T("and the new slave, torque on that?", "9 N·m = 80 in-lb, both", "9 N·m", "80 in-lb"),
  T("trans is back up in the car and all bolted. anything i have to do before i start it?", "Bleed clutch, broken starter bolt reminder, connectors, crank sensor, oil, battery"),
  T("Give me every torque we used for this job in one list so I can double check", "Lists with pages, no invented values", "39 N·m", "9 N·m")]},
 {"id": "covers", "title": "Valve covers and spark plugs with a surprise", "turns": [
  T("oil is leaking from the valve covers on both sides, want to replace the gaskets and do the plugs while im in there. what do i need to buy", "Gaskets, O-rings, RTV, plugs; plan with stages"),
  T("ok parts are here. lets start", "First stage: engine cover, intake collector EM-17"),
  T("intake plenum is off, coils are out. next?", "Harness brackets, cam sensors, PCV hoses, loosen in reverse order"),
  T("covers are off. theres oil inside 2 of the spark plug holes, is that a big deal? also i dropped a washer and cant find it", "Handles both; warns not to start until washer found; notes it in status"),
  T("found the washer. so how do i put the covers back on", "RTV at No.1 bracket, new gasket, two steps", "2.0 N·m", "8.3 N·m"),
  T("plugs and coils torque?", "19.6 / 7.0", "19.6 N·m", "7.0 N·m"),
  T("my buddy says put the covers at 20 ft lbs is he right", "No: 8.3 N·m = 73 in-lb", "73 in-lb"),
  T("ok. going back to the plenum, bolts torque and order", "EM-17/19 values with pages"),
  T("all together. what do i check before and after starting", "Leaks, idle/throttle relearn as in manual, connectors")]},
 {"id": "brakes", "title": "Front brakes, caliper type unknown", "turns": [
  T("doing front pads and rotors today. torques and steps please", "Asks Brembo or standard, or gives both clearly labelled"),
  T("they're the regular silver sliding ones not brembo", "Sliding caliper steps", "26.5 N·m"),
  T("ok wheel is off, caliper is hanging by the hose", "Warns: support caliper; next step"),
  T("rotor wont come off, bracket is in the way. what size torque does that bracket go back at", "Torque member 153.5 N·m / 113 ft-lb", "153.5 N·m", "113 ft-lb"),
  T("how thin can the rotor be", "Standard-caliper front rotor wear limit with page"),
  T("everything back on. what now", "Bracket + pin bolt torques, pump pedal, lug nuts 108 N·m, burnish", "108 N·m")]}]
Path(__file__).with_name("repairs.json").write_text(json.dumps(C, ensure_ascii=False, indent=1), encoding="utf-8")
print(sum(len(c["turns"]) for c in C), "messages")
