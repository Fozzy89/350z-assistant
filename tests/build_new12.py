import json,sys,re,glob
sys.stdout.reconfigure(encoding='utf-8')
old={x['id']:x for x in json.load(open('tests/new9.json',encoding='utf-8'))}
ids=set()
for p in glob.glob('build/model_tests/n9_parts/report_*.txt'):
    for l in open(p,encoding='utf-8'):
        c=l.split('|')
        if len(c)>3 and c[2].strip() in('high','medium') and c[0].strip().isdigit(): ids.add(int(c[0]))
def mk(i,a,k): return {'id':i,'ask':a.strip(),'kind':k,'answer':'','must':[],'pages':[],'sheet':''}
fresh='''oil stick reads higher than when i filled it, didnt add any
drain plug just keeps turning but its not dripping, can i drive to work
do i have to pull the motor to clean the oil pickup screen
cyl 3 and 5 both low on compression, what does that tell me
cyl 4 is at 90 psi, which ones do i compare it to
trans fluid smells burnt, should i flush it all out
muffler pipe is hanging, can i get it home 10 miles
does it need any relearn after the engine was apart
at 105k miles now, whats overdue
both main bearing letters on the block, what are they for
window glass fell in the door, how do i get it up
clock spring swap, whole order please
front brake bleed screw order and when do i top up the bottle
front ball joint bad, knuckle or arm, what do i buy
only the outer pad is gone on one side in front
o ring numbers for the drier on the ac
defrost only, changing the flap motor, anything to relearn
scanner has no power when i plug it in
hose at the bottom of the radiator went flat overnight
long block is here, make me a list of parts to swap over
paddle side does nothing, wont go to manual
colored chain links are off after i spun it a few turns, did i mess up
bolt at the bottom of the rear shock, wheres the nut
gas pump keeps clicking off when i fill it
fans, can i make them run without a scan tool'''.split('\n')
fix=[dict(old[i],kind='fix12') for i in sorted(ids)]+[mk(9600+i,a,'fix12') for i,a in enumerate(fresh)]
new='''engine shuts off going around a long right turn with a quarter tank
misses only when its raining
cylinder 2 misfire followed the coil, so what now
swapped the coil and cyl 2 still misses
engine shakes at idle but no codes at all
hesitates only on the first drive of the day
popping sound under the car when i let off the gas
revs hang when i let off
sounds like marbles when i go up a hill
high idle in the cold for how long is normal
whistling from the engine bay at idle
loud suction noise and stumbling after i did the air filters
brake cleaner sprayed on the intake changed the idle, meaning what
fuel pressure drops right after shut off
pump runs but pressure is only 30 psi
injector o ring leaks a bit of gas when cold
fuel filter where is it and when does it get changed
evap smoke came out near the back of the tank
gas door is stuck shut and im on empty
coolant in cylinder 6 plug hole
bubbles in the radiator with the engine running
heater hose split at the firewall
thermostat, how do i test the old one in a pot
what coolant and how do i mix it
fan runs after i shut it off
oil pressure sensor leaks oil out the plug
how do i drain the oil completely and how much goes back
oil in the air intake pipe
found glitter in the oil filter
engine knocks for one second at cold start then quiet
alternator pulley squeals with the belt off when i spin it
idler pulley is rough
crank seal in front leaks, how do i swap just the seal
cam sensor code after i did the valve cover
p0340
p0345 and it cranks long
p0021 only on one side
p0174 only
p0300 on the highway only
p0140
p0420 after a misfire i fixed
p0118 right after i did the plenum
p0123
p2138
p0615
p1550
p1574
u1010
c1111
c1142
abs light only, brakes feel normal
abs pump motor runs all the time with key off
brake warning light on, fluid is full
brakes grab in the morning then fine
left rear wheel locks up first on wet
brakes smoke on the front right
squealing pads, what grease and where
how thin can the rotors go, front and rear
runout on the front rotor, how do i measure
caliper bolt threads stripped in the knuckle
master cylinder leaks into the booster
hand brake cable stuck, rear wheels drag
how much free play should the brake pedal have
tie rod end torque and do i need a new cotter pin
steering wheel shakes and tie rod is loose, ok to drive slow?
power steering cooler line leaks
no power assist at idle, fine when i rev
rear toe wont come in, bolt is seized
front lower arm out, order and torque
camber is off on one side in front after a curb
rear knuckle bushing is squeaking
spring broke at the bottom coil in the rear
car sits lower on one corner
tires the staggered kind, can i rotate them
tire pressures front and rear
tpms light after new tires
spare tire on the front ok?
driveshaft center bearing, does this car have one
u joint clicks, can it be replaced
diff cover leaks, how do i reseal it
diff mount is torn
whine only on accel from the rear at 40
auto wont upshift past 3rd
auto stays in 5th and dash shows at check light
atf cooler line leaks at the radiator
auto starts only in neutral
kickdown doesnt work
shifter knob button stuck
trans pan gasket leaks, torque and order
trans pan came off and there was metal fuzz on the magnet
engine revs but car crawls after it gets hot
torque converter rattles
battery cable gets hot when cranking
starter spins but doesnt grab
click click click no crank
starter stays engaged after i let go of the key
radio memory gone every morning
fuse for the radio keeps blowing
power outlet dead
interior lights dim with the doors shut
windows do nothing on both sides
auto down works, auto up doesnt
mirrors dont adjust
rear defogger dead
wipers wont park
wiper speed only high
hood latch stuck closed
door lock spins with the key
immobilizer light blinks fast, one key works one doesnt
hatch struts, how do i change them
water drips in by the rear hatch
seat belt light stays on buckled
seat motor clicks but doesnt move
passenger airbag off light stays off with nobody there
ac smells like chemicals
ac pressures 60 low 150 high
ac pressures 20 low 120 high
ac compressor clutch gap
blower only blows on speed 4
heat blows cold on the driver side only
cabin filter where
speedo jumps around
tach dead
oil temp gauge pegged
odometer blank
clunk under the floor when shifting into reverse
exhaust gasket at the cat leaks, do i need new bolts
exhaust hanger broke off
heat shield buzz at 3000
manifold to head gasket which way does it go
flex plate cracked
engine mount broke, revs make it jump
knock sensor code after the engine swap
valve spring height and what to check on them
crank end play measured .014 inch
piston skirt scuffed, can it be honed
cam lobes worn, limit?
oil pump clearances
block deck and head can be cut how much'''.split('\n')
seen={re.sub(r'\W+',' ',x['ask'].lower()).strip() for p in glob.glob('tests/*.json') for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
new=[a for a in new if re.sub(r'\W+',' ',a.lower()).strip() not in seen]
n=[mk(9700+i,a,'new12') for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}-({x['id'] for x in n+fix})
assert not used & {x['id'] for x in n}
json.dump(fix,open('tests/fix12.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); json.dump(n,open('tests/new12.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('fix12',len(fix),'new12',len(n),sorted(ids))
