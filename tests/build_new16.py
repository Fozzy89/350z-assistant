"""Set 16 (Dec 29, 2026): unseen single questions, ids 14000+. No answers given, graders use the manual."""
import json,re,glob
new='''temp needle climbs only in traffic with the ac on
fan runs after i shut it off, normal?
one fan spins the other doesnt
heater blows cold at idle and hot when driving
bubbling sound behind the dash
sweet smell and film on the inside of the windshield
passenger floor is soaked
driver floor wet after rain
water dripping under the car after ac, clear
hiss under the dash when i step on the brake
pedal goes down slow at a red light
abs kicks in at like 5 mph every stop
pads are at 3 mm, how long have i got
one rear pad worn to metal other one fine
wheel is really hot on the right front after a drive
brake fluid is black
rear drum part inside the rotor rattles
rotor screws or not, how do they come off
caliper pin wont slide
crossed the bleeder threads
bled it and got them in the wrong order
steering has play in the center
steering wheel doesnt come back by itself
power steering belt side squeals at full lock
rack boot torn
inner tie rod how tight and which washer
tire wears on the inside edge in front
camber can i set it in front on this car
what tire pressure front and rear
lug nut torque
one stud spins with the nut
wheel lock key stripped
spare tire on the back, ok?
noise like an airplane from the back that gets louder with speed
clunk from the back when i let off the gas
driveshaft center bearing on this car?
driveshaft bolts can i reuse and which way does it go
diff oil what kind and how much
diff fill plug wont come out, i already drained it
oil on the outside of the diff at the front
whine from the back only on the gas
trans fluid check without a dipstick handle, how
trans fluid is brown and smells
goes into reverse with a bang
no 5th gear
stuck in 5th or one gear and wont shift
park doesnt hold on a hill
key wont come out, its in park
shifter button stuck in p
trans cooler line leaks at the radiator
torque converter bolts and how do i get to them
trans mount bolt torque
engine mount broke how do i tell
engine rocks when i rev it
oil change, how much and what torque for the plug
drain plug threads gone
oil filter left the old rubber on
put 10w40 in it
oil on the driver side of the block near the back
oil in the air pipe
smokes when i start it after sitting overnight
burning oil smell, drips on the exhaust
which cylinder is number 1 and where are the others
p0300 p0302 p0304
p0011
p0021 right after an oil change
p0340 and p0345
p0171 only
p0174 and whistle
p0101 after i cleaned the filter
p0113
p0118
p0222
p0420 but not p0430
p0455
p0456 again after new gas cap
p0461
p0605
p0705
p0744
p1148
p1211 and p1212
p1574
p1610 to 1615
p1720
c1115 and c1118
c1143
b1049
u1001
spark plug broke in the head
coil bolt hole stripped
coil connector clip broke
knock sensor where is it and how do i get there
plenum bolts order and tight how much
injector stuck in the rail
fuel rail o rings which color goes where
fuel pressure should be what
gas smell after i did the pump
tank wont fill, nozzle keeps clicking off
crank pulley bolt how tight and how to hold it
crank pulley wobbles
water pump cover bolt broke
cam sprocket bolt torque
timing marks dont line up after 2 turns
tensioner pin still in it i think
how much can i shave off the head
valve lash numbers cold
crank seal leak front, can i do it in the car
alternator bolt torque and plug
starter bolts, two of them
battery which side is ground and which first
fuse keeps blowing number 11
fuse for the horn
left blinker blinks fast
low beam out on one side, bulb is good
high beams dont work
reverse lights dont work
wipers stop in the middle of the glass
horn doesnt work since steering wheel was off
airbag light blinking after seat was out
window goes down but not up
window drops an inch when i open the door, stopped doing it
door wont open from inside
hatch wont open
mirror glass came off
gas gauge stuck on full
speedometer dead
oil gauge shows zero but it runs quiet
radio dead and clock dead
ac clicks on and off fast
ac works on one side only
fan only works on high
dash out, what airbag stuff first
seat belt wont pull out
front bumper off, where are the clips
hood wont latch
hood wont open, cable pulled out'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new16' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':14000+i,'ask':a.strip(),'kind':'new16','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new16' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new16.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
