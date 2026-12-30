"""Set 9 (Dec 28, 2026): unseen, written without looking at the sheets, for his car (5AT coupe, standard brakes). No answers given: graders judge against the manual."""
import json,re
from pathlib import Path
T="""rad fan only runs on one side, is that normal
temp gauge sits lower than it used to on the highway
heat only works when im moving
found coolant crust under the front of the plenum
sweet smell inside and the windshield fogs up greasy
how do i get all the air out after a coolant change on this thing
lower rad hose collapsed when it cooled down
pulled the radiator cap warm and it spit at me, now its low
timing cover seeps oil by the ac compressor side
valve covers leak into the plug wells, whats the whole job
oil level went up not down since last month
oil smells like gas
used 10w40 because thats what i had, ok?
oil filter wont budge
drain plug spins and wont tighten
ticking up top that goes away after a minute
deep knock when i blip it warm
one long whine that follows the rpm, not the road speed
belt squeals when i turn the wheel at a stop
belt walked off a rib, whats out of line
what tension do the two belts need
cranks strong no spark on any of them
no fuel pump noise when i turn the key
starts then dies in 2 seconds every time
starts fine cold, hot restart takes forever
idle drops and almost stalls when i put it in drive
idle stuck at 1500
surges at a steady 40 mph
bogs when i floor it then clears up
wont rev past 2500 or so
backfires through the intake once in a while
fuel gauge reads half when its full
it takes 3 clicks at the pump and shuts off
filled it with e85 by accident
p0128 but the gauge looks normal
p0031 and p0037 same time
p0442 after i did the fuel pump
p0507 after i cleaned the throttle bodies
p1148 what is that even
p0725
p0850 on an automatic?
u1001 comes and goes in the rain
c1130 on the scanner with vdc light on
airbag light blinks, scanner says b1049
code reader wont connect at all
where are the grounds on this car, i want to clean all of them
which fuse is the ecu
relay box clicks like crazy with the key on
battery light came on at a red light then went away
alternator puts out 15.6 volts
charged battery is flat again after two days
jump started it backwards for a second
tail lights stay on with the key out
one low beam pink and flickering then off
third brake light out, how do i get in there
high beams work low beams dont on both sides
turn signal ticks fast on the left
horn works sometimes when i turn the wheel
wipers stop halfway up the glass
washer fluid sprays only on one side
driver window drops a little when i open the door, is that on purpose
passenger window goes down not up
window glass came off the track inside the door
door wont open from outside, inside is fine
key fob range is like 2 feet
trunk hatch pops back open
hatch falls on my head
seat wont slide back anymore
rattle behind the dash over bumps
carpet wet on the passenger side only
ac cold on the highway warm in traffic
ac clutch clicks on and off every few seconds
i cracked the ac line taking the condenser loose
compressor locked up, what all gets replaced
how much 134a and how much oil in the system
air only comes out the defrost
steering wheel is off center after a pothole
steering pulls left only when braking
clunk when i turn the wheel sitting still
wheel shakes at 65 but not at 50
inner edge of the rear tires is bald
back end feels loose in corners
creaks from the front when i pull in the driveway
power steering fluid foams over
power steering line burst, how do i swap the high pressure one
rack is leaking at one boot, seals or whole rack
front hub has play when i rock the tire top to bottom
how do i press the front wheel bearing in
wheel stud snapped, how do i change it in the front
rear wheel stud, same question for the back
wheel is stuck on the hub
lug nuts keep coming loose on one wheel
brake pedal goes to the floor after sitting overnight
brake pedal is hard as a rock in the morning
pads down to metal on one front side only
inner pad worn way more than the outer
caliper piston wont go back in the rear
parking brake holds nothing after new rear rotors
rotor screw is stripped
brake line rusted through over the diff
brake fluid is black, whats the whole flush order
abs kicks in when i stop slowly at a light
vdc off light wont go off
pulsing in the pedal but rotors are new
what do i torque on the whole front caliper job
trans slams into drive in the morning
trans flares between 2 and 3
manual mode doesnt shift anymore
shifter stuck in park even with the brake pressed
trans fluid is pink on the ground after parking, front of the pan
how do i do a proper fluid drain and fill on the auto
trans temp got hot towing, what now
no drive no reverse all of a sudden
vibration through the floor at 70 and up
driveshaft bolts, reuse them?
clunk from the diff when i go from park to reverse
diff seal leaks on one side where the axle goes in
diff oil what kind, its an auto car, is it an lsd
axle boot is torn, can i just do the boot
how do i take out a rear axle
rear shock swap, does the spring have to come out
upper control arm front, ball joint torn, how do i change it
compression rod bushings leaking fluid
torque for everything on the rear lower arm
sway bar link snapped off
exhaust broke loose in the middle
cat rattles
o2 sensor is rusted solid
header studs broke on the drivers side
both cats glow red
smoke from under the hood by the passenger side, smells like oil
cylinder 5 has no compression
leakdown says exhaust valve on 3
head gasket kit is here. what order do i take it apart
head bolts new or old, and the exact angles
timing chain has slack, how do i know its worn
marks dont line up after i put the chain on
crank pulley bolt, how tight and how do i hold it
bearing clearance on the mains, how do i pick new shells
piston ring gaps, what am i looking for
what are the block and head flatness limits
valve clearance numbers intake and exhaust
engine swap, just the long block. what do i move over
first start after the rebuild, what do i do in what order
oil pump pickup o ring, can i get to it with the engine in
how do i hang the engine to do the mounts
car sat 3 years in a barn, dad wants to start it today
what should i check before a 600 mile trip
120k service, what does nissan want
underbody shield bolts missing, which ones matter
jacking points, where do i put the stands
"""
q=[l.strip() for l in T.splitlines() if l.strip()]; assert len(q)==len(set(q))
R=[dict(id=9200+i,ask=a,kind='new9',answer='',must=[],pages=[],sheet='') for i,a in enumerate(q)]
json.dump(R,open(Path(__file__).with_name('new9.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(R))
old={re.sub(r'\W','',x['ask'].lower()) for f in Path(__file__).parent.glob('*.json') if f.name!='new9.json' and isinstance((d:=json.load(open(f,encoding='utf-8'))),list) for x in d if isinstance(x,dict) and 'ask' in x}
print('asked before:',[a for a in q if re.sub(r'\W','',a.lower()) in old])
