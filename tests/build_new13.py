"""Set 13 (Dec 29, 2026): unseen single questions, ids 9900+. No answers given, graders use the manual."""
import json,re,glob
new='''car died in the driveway, cranks strong, no fuel smell at the tailpipe
smells like raw gas right after i park it in the garage
ran it with the oil cap off for a day, oil everywhere
oil pressure gauge near zero at hot idle but comes up when i rev
rattle at start that lasts 5 seconds after sitting a week
one bank has no power, exhaust on that side is cooler
replaced both cam sensors, still p0340
timing cover leaks at the bottom corner, can i just smear some rtv on it
how tight are the bolts on the timing cover and is there an order
cam caps are off, how do they go back on and in what order
valve clearance on number 3 exhaust measured .016 inch, good or bad
which way does the dot face on the piston
rod bolts, reuse or new, and how do i tighten them
main bolts torque and angle
ring gaps i got .025 on the top ring
cylinder bore is .002 out of round
spun rod bearing, crank journal feels rough
head bolts, how do i know if they are stretched
head is warped .005
put the head on, forgot to clean the oil out of the bolt holes
tensioner pin wont go in the hole
little chains on the cams, what lines up with what
water pump out, coolant went down inside the front cover
water pump bolts and seal, which o ring goes where
thermostat housing leaks after i put the new one in
bleeder plug on the heater hose, what is it for
radiator cap holds how much pressure, how do i test it
upper hose hard as a rock right after start
one of the fans rattles, is there a spec for current
heater core flush, which hose is in and which is out
plastic tank on the radiator cracked, can i glue it
pulled the plenum and found a bolt missing underneath
upper intake torque sequence please
throttle body cleaned, now idles at 1500
throttle body bolts and gasket, how tight
intake tube cracked, can i tape it for the week
injector clips lost one, do i need it
fuel rail bolts, steps?
fuel line quick connector wont come apart
opened the fuel line and gas sprayed in my face
how do i get the seat out to reach the fuel pump
siphon the tank, how, it wont go in
pump assembly is in, gauge now reads empty all the time
vent valve by the canister, how do i test it
purge valve clicks at idle, is that normal
p0455 and the cap is fine
p0011 and p0021 together after an oil change
p0101 after i put in a filter with oil on it
p0171 and p0174 both, no whistle
p0304 then moved the coil and its still 4
p0327
p0335 stalls hot
p0441
p0463
p0500
p0507
p0605
p0700 only thing my reader shows
p1211
p1212 with p0101 at the same time
p1421
p1564
p1610
p2135
p2138 and pedal does nothing
u1001
b1049 or something, airbag light blinks
c1105 and c1106
c1143 after steering work
hub nut torque in front, do i need a new one
front wheel bearing whole job, press or no press
compression rod bushing is torn and leaks fluid
strut mount nut spins with the shaft
which spring seat position, spring end against what
top strut nuts and lower bolt numbers
sway bar link broke, can i drive without it a few days
rear shock lower bolt frozen
rear upper arm, does it need a press
axle boot is torn on the inside, grease all over
axle nut size and torque, and does it get a pin
diff oil came out gray with fine paste on the plug
diff pinion seal leaks, can i just take the nut off
driveshaft bolts, are they one time use
subframe bushings, whole thing has to come down?
steering rack boot torn, change only the boot
inner tie rod has play, does it come apart from the rack
power steering fluid foams and pump whines
steering wheel is off center after rack job
tilt lever wont hold the wheel
steering lock light or key stuck in on position
abs sensor broke off in the knuckle
brake line rusted through at the rear
brake hose twisted a half turn after the caliper job
new master cylinder, bench bleed or not
pedal is hard and hisses when i press
rear pads, does the piston screw in or push in
wear sensor squeal thing broke off the pad
rear rotor stuck on, drum inside grabbing
rear wheel studs, change one
shifter stuck in park with dead battery
trans leaves a red puddle at the front of it
torque converter bolts, how many and how do i reach them
trans bolts to engine torque, are they all the same
tcm got wet, can i swap in a used one
trans mount torn, how to change
shift lever moves but display shows nothing
bangs into 2nd when cold
output speed sensor in the trans, can i get to it
new battery, now windows and idle act strange
battery light flickers at idle with ac on
alternator reads 16 volts
draws 400 milliamps with everything off
fusible link blown at the battery, which one feeds what
low beam out on both sides, high works
xenon headlight pinkish and goes out
brake lights stay on when parked
turn signal fast on the left
reverse lights dont come on
horn blows when i turn the wheel
wiper linkage came off
washer only sprays one side
window goes down 2 inches when i open the door, doesnt anymore
door handle outside broke, how do i open it
hatch wont latch, bounces
key fob battery which one and how to pair
glove box light and lock
clock and center display dead
bose radio no sound from left side
seat belt wont pull out after a small crash
airbag went off, what all gets replaced
steering wheel airbag out, how long to wait
windshield wipers smear, blade length
evaporator freezes up
ac belt side bearing screams with ac off
ac works while driving but not at idle
how much refrigerant and which oil after compressor swap
no heat at idle, heat when driving
vent door clicks behind the dash
water in passenger footwell'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new13' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':9900+i,'ask':a.strip(),'kind':'new13','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new13' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new13.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
