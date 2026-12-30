"""Fresh set 3 (Dec 27, 2026, 4 PM): unseen, no expected answers. Chats lean on what set 2 showed: things drained, taken off for access, guesses without a test."""
import json
C={
'p_waterpump':["water pump is leaking i think","coolant drips at the front of the engine","how do you know its not a hose","ok its the pump. what all has to come off","timing cover is off. chain stays on right?","pump is out, the hole is full of coolant and some ran down in the oil pan","new pump in, torques","everything back together can i start it"],
'p_clutchmaster':["clutch pedal stays on the floor","pulled it up by hand, goes back down","fluid is low in the clutch reservoir","ok its the master, brake fluid all over the pedal","how do i get it out","new one is in. bleed how, im alone","pedal feels ok but grinds going into reverse"],
'p_oilpan':["hit something on the road, oil pan is dented and wet","can i drive it home 10 miles","ok towed it. whats needed to swap the pan","undercover and oil are out. bolts are out, pan wont come off","its off. there is metal shavings in it","new pan on when can i fill oil","how much oil and torques"],
'p_ballast':["right headlight goes off after a minute","turns back on when i switch it off and on","so ballast?","how do i get the headlight out","bumper is loose. now what","touched the new bulb with my fingers, problem?","its in, light works but points at the ground"],
'p_wheelbearing':["humming noise from front left gets louder with speed","louder when i turn right","jacked up, wheel has a tiny bit of play","can i press in just the bearing","caliper is off hanging, what next","old hub is out, abs wire was still plugged in and i pulled on it","new hub on, torques please","abs light is on now"],
'p_powersteer':["steering got really heavy all of a sudden","belt is gone lol","had one on the shelf, how do i put it on","tensioner is hard to move, which way","belt on. steering still heavy and whining","fluid is foamy","how do i get the air out","good now. anything i need to look at because it ran without the belt"],
'p_noheat':["no heat from the vents","engine temp looks normal","one heater hose hot the other cold","flushed it, now both hot, still cold air","can i drive in winter like this","it heats now but only on the drivers side"],
'p_tpms':["tire light on","all at 35","it blinks first then stays on","one sensor dead then? which one","can the tire shop do it or me","new sensor in light still blinks"],
'p_crankleak':["oil on the crank pulley and slung around it","front main seal?","do i need to take the timing cover off for that","belt is off. pulley bolt wont budge, engine turns with it","got the pulley off, scratched the crank a little with the screwdriver","new seal in, how deep","pulley bolt torque, i have no angle gauge","started it, belt squeals"],
'p_drainedwrong':["did an oil change but i think i drained the transmission by accident","6 speed","the car still has old oil in the engine plus 5 new quarts then","havent driven it, just idled a minute","ok drained some, how do i know its right now","what do i put in the trans and how do i fill it","is anything damaged"],
'p_mirrorsmall':["drivers mirror is broken off","can i order just the glass","whole mirror then, how does it come off","also my window makes a clunk going down","and the dome light stays on","where is the fuse for that"],
'p_sellercheck':["looking at another 07 350z to buy for parts maybe to fix, what should i check","seller says it needs a starter","it cranks slow and clicks","there is white stuff under the oil cap","coolant is brown","he says it was sitting for a year","would you drive it home 60 miles"],
}
Q="""how do i get the plenum off, just the steps
front caliper bracket bolts torque
brembo rear caliper bolts torque
how thin can the rear rotor get
what oil weight if its really cold here
lower control arm to knuckle nut torque front
steering wheel nut torque
camshaft sprocket bolt torque
connecting rod bolts torque and angle
main bearing cap bolts order
oil pressure at idle hot
what is the ignition timing supposed to be
idle speed in drive
how do i test a coil
maf sensor voltage at idle
throttle relearn how
how do i test the starter relay
alternator output how many amps
parasitic draw test how
where is the obd port
p0011 meaning
p0335 what do i check
p0102 what now
p0128
u1000 code
p1572
c1130 abs code what
tcs light comes on in turns
brake pedal goes down slow at a red light
brakes squeak after new pads
handbrake cable replacement how
clutch slips in 5th and 6th
shifter feels loose sloppy
reverse light doesnt work manual
clunk when i let the clutch out
vibration when i press the clutch
transmission wont go in gear when cold
automatic slips from 3 to 4
whats the torque converter bolt torque
front end clunks over bumps
rear end feels loose on the highway
inner tire wear front
what alignment numbers should i ask for
tire size front and rear stock
can i rotate the tires
ac smells like old socks
blower only works on high
heater hose replacement
fan runs after i turn the car off
overheats only in traffic
radiator hose burst on the highway what now
exhaust leak sound at cold start
hydrocarbon smell in the garage overnight
fuel pump how to test
fuel filter change
gas smell after filling up
trunk hatch struts dont hold
rain gets in at the top of the window
where does the 6mm pin go when i do the belt
i forgot to torque the wheels and drove 50 miles""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=601+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
