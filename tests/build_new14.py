"""Set 14 (Dec 29, 2026): unseen single questions, ids 12000+. No answers given, graders use the manual."""
import json,re,glob
new='''engine cranks fine but no spark on any plug
fuel pump doesnt hum when i turn the key
cranks slow and clicks, battery reads 12.6
starts then dies after 2 seconds, security light on
shuts off at red lights when hot then restarts
engine wont go over 2000
burning oil smell and smoke from the left side
white smoke in the morning only, coolant drops a little
knock from the bottom that gets louder with throttle
ticking on top that follows engine speed, oil is full
engine shakes only in drive at a stop
overheated till it pegged, let it cool, now what
drove it with no coolant for 2 miles
oil looks like chocolate milk under the cap only
oil filter housing leaks
oil pan bolts order and torque
got the lower pan off, the rtv is like glue, pry where
chain guide broke, pieces in the pan
cam sprocket bolt torque, how do i hold the cam
turned the crank with the chain off, did i bend valves
crank pulley bolt, how tight, and how do i hold it
front crank seal, can i do it without pulling the cover
rear main seal leaks, trans has to come off?
which piston goes in which hole, the marks on top
rod cap got mixed up with another one
bearing shells have colors or grades, how do i choose
wrist pin clips came out bent, reuse?
honed the cylinders, how do i wash them
valve stem seals, head on or head off
valve guide loose, spec?
valve lifter grades how do i pick one
head gasket, which side up and does it need spray
head bolts loosened in the wrong order, is the head ruined
engine is out, how do i lift it, where are the hooks
engine mount bolts torque
motor going back in, what order do i hook stuff up
first start after rebuild, what do i do
broke a spark plug off in the head
spark plug gap and torque
coil bolt stripped in the valve cover
pcv valve stuck, how do i test it
plenum gasket, new one or reuse
vacuum hose on the back of the intake fell off, where does it go
intake manifold bolts order
exhaust stud snapped flush with the head
o2 sensor seized in the cat
smells like rotten eggs
hissing under the hood when idling
gas pedal feels sticky
fuel gauge stuck on full
gas smell inside the car after filling up
fuel pressure regulator, where is it and whats the pressure
injector o rings, which is the green one
p0037
p0102 and p0113 came together
p0138
p0300 only when wet out
p0327
p0340 and p0345 both
p0420 with new cats
p0456
p0500
p0605
p0705
p0717
p0731 p0734 slipping
p0744
p0840
p1217
p1572
p2a00
u1001
b1320
c1130
c1155 brake fluid level
abs and vdc light on after wheel bearing
front end shakes at 65 only
shakes when braking from high speed
pulls left all the time
steering is heavy at low speed, light on the highway
clunk when turning into the driveway
tires wear on the inside in the back
front strut whole job torque numbers
lower arm bolts tighten hanging or on the ground
rear spring out, how, without a compressor
knuckle front, take off steps
tie rod end stuck, how do i get it off
rear toe bolt frozen solid
wheel stud snapped in front
diff whines on decel
diff fluid type and how much
axle clicks when i take off
driveshaft vibrates after trans job
trans fluid check, how, there is no dipstick handle
trans slips when hot
no reverse, forward is fine
wont shift out of first
trans cooler lines leak at the radiator
bolted the trans up and the engine wont turn by hand
torque converter dropped out when i pulled the trans
valve body out, little balls fell out
brake pedal sinks slow at a stop
brake caliper piston wont go back
front caliper bracket bolt torque and pad bolt
rotor minimum thickness front and rear
bled brakes, still spongy
parking brake shoes adjust how
parking brake cable replacement
brake booster check valve test
brake fluid got in my eye and on the paint
alternator out how, top or bottom
starter out how
battery died overnight twice this week
whole dash went dead while driving
headlight aim
key turned but nothing at all happens
power window goes down but not up
mirror wont fold or move
door lock clicks but doesnt open
sunvisor and roof panel off
center console out
dash out for heater core, steps
seat wont slide
airbag light on after i unplugged the seat
wiper motor runs but arms dont move
horn dead
cruise wont set
ac blows warm, both fans run
ac compressor clutch gap
ac line o ring size and torque
heater blower only on high speed
windshield leaks at the top corner
bumper cover front off
fender off
jacked it up on the wrong spot, dented the floor
can i tow it with the back wheels on the ground'''.split('\n')
norm=lambda s:re.sub(r'\W+',' ',s.lower()).strip()
seen={norm(x['ask']) for p in glob.glob('tests/*.json') if 'new14' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict) and x.get('ask')}
dup=[a for a in new if norm(a) in seen]; new=[a for a in dict.fromkeys(new) if norm(a) not in seen]
n=[{'id':12000+i,'ask':a.strip(),'kind':'new14','answer':'','must':[],'pages':[],'sheet':''} for i,a in enumerate(new)]
used={x.get('id') for p in glob.glob('tests/*.json') if 'new14' not in p for x in json.load(open(p,encoding='utf-8')) if isinstance(x,dict)}
assert not used&{x['id'] for x in n}
json.dump(n,open('tests/new14.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(n),'dropped as already asked:',dup)
