"""Set 17 (Dec 29, 2026): unseen single questions, ids 15000+. No answers given, graders use the manual."""
import json,re,glob
new='''car sat 8 months what do i do before i start it
cranks slow when hot fine when cold
starts then dies right away every time
long crank after i filled the tank
stalls when i come to a stop
idle hunts up and down 600 to 1200
hesitates when i floor it
no power over 4000 rpm
cuts out in long right turns
backfires through the exhaust when i let off
whistling noise only on the gas
sounds like a tractor at cold start then quiet
rattle under the car at idle, heat shield?
rotten egg smell from the exhaust
exhaust manifold bolts broke off
o2 sensor wont unscrew
which o2 sensor is bank 2 sensor 2
raw fuel smell and black plugs all six
white smoke only on cold mornings
steam from the front after i parked
lost all the coolant and i cant see a leak
coolant looks like chocolate milk
overheats only on the highway
radiator hose collapsed when it cooled down
thermostat which way does it go in
can i use green coolant from the parts store
how do i drain the engine block too
water pump weep hole dripping
oil in the coolant tank
belt keeps walking off the pulley
belt tensioner bounces
alternator puts out 16 volts
battery dies in 2 days
battery light comes on only at idle
jump started it backwards
all the dash lights came on at once
car wont go over 2500 in park
trans shifts hard 1 to 2 when cold
trans flares between 2 and 3
shudder at 40 mph light gas
manual mode doesnt work
at check light blinks when i start it
trans pan gasket which one and bolt torque
how do i pull codes for the trans with no scanner
shift cable or rod on this car, its sloppy
driveshaft vibration at 60 after i had it out
rear axle clicks when i turn
axle seal leaking on the diff left side
rear wheel bearing how do i press it
front hub bolts torque and is the bearing separate
abs sensor wire torn in front
slip light and vdc off light on together
brake pedal pulses when stopping from 70
handbrake pulls up all the way to the top
parking brake shoes how do i adjust them
brake light on but fluid is full
brakes stuck on after it sat in the rain
rear caliper piston push or screw in
brake line rusted through by the tank
master cylinder leaking into the booster
booster test how
car pulls left all the time
steering wheel off center after tie rod
shakes in the steering wheel at 65
clunk over speed bumps front
lower ball joint can i change just the joint
compression rod bushing torn
sway bar link nut just spins the stud
front shock leaking oil do i need both
rear springs which way is up
ride height is lower on one side
tpms light blinks for a minute then stays on
can i use an impact on the lug nuts
wheel spacer ok or not
starter motor just spins and doesnt turn the engine
flex plate cracked how do i check
crank sensor where is it
cam sensor bank 2 swap how
maf sensor cleaning ok on this car
throttle bodies cleaned now it idles at 2000
gas pedal has no response, check light on
pcv valve where is it
intake manifold gasket reuse
valve cover gasket bolt order
spark plug tube has oil in it
compression numbers what is normal and how low is too low
leakdown shows air in the intake
head bolts can i use them again
piston ring gap
main bearing how do i pick the right size
rear main seal with the trans out how do i put it in
oil cooler or oil filter housing leak
oil pressure sender leaking
fuel injector resistance
fuel filter where is it
fuel level sensor two of them?
gas cap light but no code
heated seat burns me
power seat stuck
door lock clicks by itself
remote range is bad new battery didnt help
key fob programming myself
alarm goes off at night
trunk light stays on
sunvisor light hot
third brake light out
fog lights on this car?
turn signal lever doesnt cancel
wipers stop in the middle
washer pump runs no water comes
defroster rear only half works
cigarette plug dead
stereo has power no sound
antenna broken
cluster lights out at night
clock resets every start
ac compressor locked up can i drive
ac drain clogged how do i clear it
ac smells like vinegar
blower squeals
heater hose at the firewall popped off
bumper cover bolts front and rear
fender liner loose rubbing the tire
headlight foggy inside
door sags, hits the striker
door glass rattles
door handle outside broke
hatch struts dont hold
mirror wont fold or move
side skirt off after a curb
jack points where exactly
tow hook where does it go
can i flat tow it
how do i put it in neutral with a dead battery'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new17' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':15000+i,'ask':a.strip(),'kind':'new17','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new17' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new17.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
