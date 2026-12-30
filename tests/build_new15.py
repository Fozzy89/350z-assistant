"""Set 15 (Dec 29, 2026): unseen single questions, ids 13000+. No answers given, graders use the manual."""
import json,re,glob
new='''engine died on the highway and wont restart, cranks faster than normal
one click from the starter then nothing, lights stay bright
starts only if i hold the gas down a little
long crank every morning, fine rest of the day
rpm drops and almost dies when i turn the wheel at a stop
cuts out at 6600 like it hits a wall
smells like burnt plastic near the fuse box under the hood
puff of blue smoke after idling a long time
clatter from the front of the engine only when warm
squeal for 2 seconds at start in the rain
both exhaust pipes drip water, is that the head gasket
coolant in the overflow is brown
low coolant but no puddle anywhere
oil light flickers on hard braking
too much oil in it, about a quart
oil cap wont come off
oil cooler or the o ring there leaks, whats the bolt torque
upper oil pan off, whats the order of the bolts
oil pump out, what do i check on it
timing chain slack guide worn, how much is too much
chain tensioner shot out when i took it off
i marked the chain with paint instead of using the links, ok?
rear timing case, where does the sealer go
number 1 at tdc, how do i know its the right one
cam bearing cap scored
cam end play spec
rocker cover bolts sequence and sealer spots
valve cover off, oil in the plug wells
what size are the plugs and how far apart
intake valves are thick with carbon, how do i clean them
valve seat width and angle
valve stem bent one, whats the stem size
which piston rings go where and where do the gaps point
rod side clearance reads .020
main cap bolts stripped the thread in the block
crank thrust bearing which side do the grooves face
flex plate bolts torque and do i reuse them
pilot thing in the back of the crank for the automatic
engine out, what do i replace while its out
ground strap by the engine, where are they all
pulled the ecm plug with the battery on
idle air volume learn wont take
throttle body gasket tore, can i use rtv
air box clips broken, does it matter
collector and plenum, what gasket goes between
egr on this car?
catalyst rattles when cold
muffler bolts rusted solid
exhaust leak at the front pipe flange, bolt torque and gasket
fuel pump fuse and relay location
fuel lines at the tank smell, which hoses are there
filled it with diesel by mistake a few gallons
p0031
p0051 and p0037
p0128
p0183
p0327
p0441
p0500
p0550
p0607
p0710
p0725
p0740
p1217
p1715
p1800
p2100 and p2135
u1000 and nothing else
b1055
c1109
c1121
c1130 and cruise wont work
tire light flashes for a minute then stays on
front left clicks when i turn at low speed
grinding from front right only when turning right
steering wheel shakes at 40 and at 70, not between
front end floats over bumps
rear end steps sideways over bumps
creaks in the back when i get in the car
front strut leaks oil, do both sides?
lower ball joint how much play is ok
upper arm in front, what do i need to take off
front hub bolts torque and the axle nut, is there one
rear hub off, bolts and nut numbers
axle shaft boot kit, how much grease
diff side seal leaks on the left, how far do i push the new one in
diff bolts at the front, how tight
clunk when i put it in drive
trans temp too hot after towing something
shudder at 45 light throttle
manual mode doesnt work with the lever
trans dipstick tube came loose
how much fluid goes in after the pan was off
trans pan bolts broke one
radiator lower hose which clamp and direction
drain plug on the radiator broke
ac belt and alternator belt how tight
front pads whole job from start
front rotor lateral runout with the wheel off how do i do it
rear caliper bolts torque
brake pedal squeaks and brake lights flicker
abs unit swap, does it need programming
pulled the abs fuse to bleed, ok?
handbrake lever ratchets but doesnt hold
battery terminal melted
car wont take a jump
headlight fogged inside, how do i open or change it
fog light bulb
third brake light cover
dash lights dont dim
radio out how
cigarette lighter fuse
passenger window switch doesnt work but driver one does
door panel off, how, and where are the hidden screws
hatch glass struts wont hold and rear wiper dead
key wont turn in the ignition
lost the only key
seat belt buckle red light
driver seat out, whats the bolt torque
both sun visors flop
washer pump runs but nothing comes out
ac condenser out steps
heater stuck on hot
defrost doesnt clear the windshield
fender liner loose rubbing the tire
side skirt off
someone jacked it by the diff cover'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new15' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':13000+i,'ask':a.strip(),'kind':'new15','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new15' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new15.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
