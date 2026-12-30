"""Set 8 (Dec 28, 2026): new7 for HIS car: automatic, hard-top coupe, standard brakes, experienced mechanics. Unseen when written."""
import json
NO={'001','004','141','145','146','177','179','204','228','229','367','368','369','370','396','424','437'}
d=[r for r in json.load(open('E:/350zPRO/tests/new7.json',encoding='utf-8')) if r['sheet'] not in NO]
for r in d:
    if r['sheet']=='012': r['ask']='starter tested bad, how do i get to it'
    if r['sheet']=='178': r['ask']='leak at the tail of the trans'
T="""184|output shaft seal on the auto leaks, can i do it in the car
184|park doesnt hold, pawl or something?
185|tearing the auto down, what order does it come apart
185|what special tools do we need to open up the 5 speed auto
186|clutch pack clearances for the auto
186|how do the one way clutches go in, which direction should they turn
186|front pump of the trans, what wear limits
187|end play on the auto rebuild, how do i measure and shim it
187|putting the valve body end of the trans back together after the rebuild, torques
180|pulling the auto, dad has a trans jack, whats the order
180|torque converter going back in, how do i know its seated
182|2-3 shift bangs, want to pull the valve body
371|no reverse but drive works
371|slips going uphill in 3rd and 4th
372|shudders at 45 mph light throttle
372|stuck in one gear, wont shift
521|p0744
524|p0733 and it revs up between gears
142|full fluid exchange on the auto how much do we need
181|shifter wont come out of park sometimes
436|key wont come out, shifter is in park
236|setting up new ring and pinion, backlash and preload
236|pinion bearing preload number for the open diff
237|limited slip diff apart, what shims and specs
238|rebuilding the rack ourselves, seals leaking
239|ps pump reseal
240|can the brake master be rebuilt
241|starter apart, brush length limit
243|need to take the heater box apart
244|ac line on the low side leaks at the fitting, whats the torque
245|door sags, how do i adjust it
246|hatch doesnt line up after a new one
249|radiator tank gasket, can we reseal it
251|rear quarter panel replacement, where are the welds and cuts
117|head is off, how flat does it have to be and what do we check
131|bottom end apart, bearing clearances main and rod
131|ring gaps and piston to wall
133|valve guide clearance and seat widths
118|picking lifters for valve lash, how do i calculate
103|lining up the chain marks, primary and secondary
130|engine coming out with the auto on it, whats first
173|dropping the rear subframe, what all gets disconnected
222|dash has to come out, order and airbag stuff
138|new ecm, what has to be programmed
128|gallery gaskets, we want to do them ourselves. plan?
451|caliper bracket bolt was finger tight, drove it all week
451|crank pulley bolt feels loose
452|dad wants to tack the muffler hanger back on under the car
452|can i heat the seized strut bolt with a torch
453|wheel bearing hums, can it wait till the 15th
453|power steering whines and leaks a bit, ok for a road trip
102|small coolant drip from the water pump, ok to drive to work
434|key snapped, engine wont turn off"""
n={}
for l in T.split('\n'):
    s,a=l.split('|',1); n[s]=n.get(s,0)+1
    d.append({'id':8000+int(s)+1000*(n[s]-1),'ask':a,'kind':'new8','answer':'','must':[],'pages':[],'sheet':s})
assert len({r['id'] for r in d})==len(d)
json.dump(d,open('E:/350zPRO/tests/new8.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(d),'questions')
h=(len(d)+1)//2
