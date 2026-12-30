"""Set 18 (Dec 29, 2026): unseen single questions, ids 16000+. No answers given, graders use the manual."""
import json,re,glob
new='''smells like coolant but only when the heater is on
it died at a light and now it just clicks
runs fine then bucks at steady 60
engine note changed after i hit a pothole
something is ticking on the passenger side of the engine
temp gauge goes up and down while driving
puddle of red stuff under the front
puddle of clear oil by the left front wheel
water dripping under the passenger side after driving
gas smell in the garage in the morning
smoke from under the hood smells like burning plastic
got a p0171 and p0174 same day
p0420 after i changed the exhaust gasket
p0507 wont go away
p0117 what sensor is that
p0128 in winter
p0725 is that the trans or the engine
u1000 what does that mean
c1130 abs light
b1049 or something airbag code
i have like 6 codes where do i start
it wont go into reverse until i rev it
slips between 3rd and 4th
trans fluid is brown not red
trans got hot on a mountain
whines louder the faster i go, from the back
clunk when i put it in drive
grinding from the rear when i back up
driveshaft center bearing on this car?
diff cover leaking at the bottom
steering squeals when i turn all the way
steering fluid foams up
rack boots torn both sides
tie rod end wont pop out
nut spins on the ball joint stud
front wheel bearing hums, which side is it
abs kicks in at 5 mph on dry road
brake pedal is hard as a rock in the morning
pads done now it squeals
rotor minimum thickness front and rear
caliper bracket bolt torque front
bleeder screw snapped off
handbrake light stays on
rear brakes smoke after a drive
wheel stud snapped can i replace it in the car
how high can i lift the front on the crossmember
changing my own tires what torque and pressure
oil change start to finish
oil filter wont come off
drain plug thread is gone
dipstick tube came out
valve cover leaks onto the exhaust
how do i get the plenum off
dropped a nut in the intake
plug broke off in the head
coil connector clip broke
which cylinder is number 4
timing cover leaks oil how much has to come off
chain guide pieces in the oil pan
how do i find top dead center
crank pulley bolt how do i hold the engine
head gasket do i have to pull the engine
heads are off what do i measure
valve clearance numbers cold
cam caps which order do they go
rod bearing spun can i save the crank
piston arrow which way
engine back in what do i do before the first start
first start after rebuild no oil pressure
starter grinds
alternator which fuse and which wires
battery which size and how do i take it out
parasitic drain how do i measure it
key wont turn in the ignition
car wont recognize my key
windows wont go down after battery change
window goes down by itself a little when i open the door
hatch wont open from outside
drivers seat wont move forward
seatbelt wont pull out
airbag light flashing
horn honks when i turn
headlight on one side is out, xenon
brake lights dont work at all
blinker is fast on the right
dash gauges die and come back
speedometer reads zero
fuel gauge never goes past half
rear defroster fuse
heat blows only on my feet
ac compressor clutch never clicks
fan runs after i shut it off
both radiator fans dead
where does the evap purge valve sit
gas pump keeps clicking off
fuel pump whine from behind the seat
no fuel pressure how do i test it
throttle body gasket torque
exhaust hanger broke
cat glowing red
engine mount broken how do i tell
motor out through the top or the bottom'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new18' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':16000+i,'ask':a.strip(),'kind':'new18','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new18' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new18.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
