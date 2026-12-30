"""Fresh set 5 (Dec 28, 2026, 1:45 AM): unseen, no expected answers. First set made for Qwen."""
import json
C={
's_plenum':["intake plenum gasket is leaking i think, whistles and idles at 1100","sprayed brake cleaner around it and the idle changed","ok lets take it off, what do i need","throttle bodies unplugged. do i have to drain coolant for this","upper part is off, dropped a nut somewhere in there","found it in the valley. gasket on dry or with sealer","tighten order and how much","idle hunts now between 700 and 1500","did the pedal thing, its good. anything else to check"],
's_rearhub':["loud hum from the back that gets worse with speed","changes when i swerve left","so which side is it","how do i check it in the garage","ok its the right one, auto trans coupe. how do i get it out","parking brake shoes are in my way","axle wont push out of the hub","new hub in, all torques please","there is a abs light now"],
's_brembo':["need to do front brakes, gold calipers","pins are rusted in solid","one pin came out other one snapped","got it. rotors look thin how do i measure","25.9 left side, 28.1 right side hmm","rotor screw? it wont come off","pads in. do i need grease and where","brake pedal went to the floor first push","ok pedal is hard now. how do i break them in"],
's_autotrans':["trans slams into drive when i start in the morning","5 speed auto 98k miles never changed the fluid","how do i even check it theres no dipstick handle","its dark brown","can i just drain and fill it","got 4 quarts out, how much back in","there was gray paste on the plug magnet","still slams, now a light came on","code p0745"],
's_injector':["misfire cylinder 5, p0305","swapped coil with 3, misfire stayed on 5","plug looks wet and smells like gas","so injector?","how do i test it before i take stuff apart","reads 3 ohms","ok going in. how do i make sure no gas sprays me","rail is up, old o rings stuck in the head","all together, it cranks but doesnt start"],
's_steerleak':["red fluid under the front drivers side","its power steering, reservoir was almost empty","can i drive to work tomorrow","where do these leak usually","its the hose at the pump","bolt for that hose torque and washers?","filled it, now it groans when i turn","still foam in the reservoir after an hour"],
's_window':["passenger window went down and wont come back up","i hear a click but no motor","rain is coming tonight what can i do now","how do i take the door panel off","motor has 12v at the plug and does nothing","new motor in, window goes up then right back down","works now. door panel has 2 clips left over"],
's_oilchange':["first time doing an oil change on this car what do i need","how do i get it up safe with ramps or jack","drain plug is really tight which way does it turn","oil is out. filter wont budge","filter is crushed now but still on","got it off, the old rubber ring is not on it","new one on. how much oil","light stayed on like 4 seconds at start","is the level supposed to be between the marks or at the top"],
's_cooling':["fans never come on, gets hot in traffic","fan 1 and 2 both dead with ac on","fuse is ok i think, which ones exactly","how do i test the fan itself","motor spins on battery power","so relay? where","replaced the box, works. but temp still creeps up at idle","radiator is cold at the bottom hot on top","can i drive it like this in winter"],
's_roadster':["convertible top stops halfway, windows are down","green light blinks","car battery was replaced last week","can i close it by hand, its about to rain","closed it. where do i start looking","trunk part of it doesnt latch on the left","where does the relay for the pump sit","works again but squeaks when folding"],
's_mixedup':["car shakes at 65 and pulls to the right","also check engine light and the ac is weak","which one first","new tires last week","tires balanced again, shake is gone, still pulls","light is p0456","gas cap looks fine","ac blows cold on the highway but warm at lights","ok so what do i do first tomorrow with only basic tools"],
's_diffmount':["bang from the back when i shift into 2nd hard","6 speed 7/2007 build coupe","someone said diff bushing","how do i see if its bad","black goo running down from it","how do i swap it. do i need to drop everything","subframe nuts are off, it wont come down","back together, torques for all of it","whine now when i coast at 50"],
}
Q="""how tight do lug nuts go
coil pack bolt torqe
valve cover bolts order and torque
oil cooler bolt or stud torque
drain plug torque engine
timing cover bolts which are different length
exhaust cam sprocket bolt, do i oil it
main bolts reuse or new
starter bolts torque automatic
alternator top bolt size and torque
rear caliper bolts standard brakes
steering rack inner tie rod torque
front compression rod to body bolt torque
rear camber arm bolt torque
driveshaft to diff flange nuts
gearbox oil fill plug torque 6 speed
differential cover bolts torque
rear axle bolts at the diff torque
engine to trans bolts 6mt lengths and torque
crank sensor bolt torque and gap
knock sensor resistance
coolant temp sensor resistance cold
fuel level sender ohms full and empty
injector resistance
cam sensor which wire is power
battery voltage engine running what is normal
fuel pump fuse number and where
which fuse is the cigarette lighter
abs fuses
what does the ipdm do
p0340 no start
p0327 and p0332 at the same time after engine work
p0137
p0303 only when wet outside
p0420 and p0430 after new exhaust
p0455 big leak
p0550
p0840
p1217
p1800
p2138
u1001
b1049
c1105
no spark on any cylinder
starts then dies after 2 seconds
loses power on long uphill
burning smell from the clutch after traffic
gear lever wont go into reverse
hissing when i press the brake
car pulls left only when braking
humming from front that stops when i brake
steering wheel is off center after tie rod
thud when i let off the gas
rear wiper runs by itself
hood struts or a stick what holds it
interior light stays on
key in the car and locked out battery dead
i put diesel in it 3 gallons
coolant in the spark plug hole""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=801+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
