"""Fresh set 6 (Dec 28, 2026, 5 AM): unseen, no expected answers. Vaguer wording, half answers, changes of mind."""
import json
C={
't_calipers':["brakes feel weak and it squeals sometimes","they are painted red idk if its the fancy ones","4 pistons i think, one bolt thing goes through the pads","pads have like 3mm left. rears too?","ok doing fronts first, how","spring thing flew off, which way does it go back","rotors have a lip on the edge, can i leave them","pedal is ok but it grinds a bit on the first drive"],
't_waterpump':["coolant drips from the front of the engine when its off","smells sweet too","pump i guess? how do i know its not a hose","weep hole is wet","how bad is this job on a scale","ok im in, chain cover thing or not? im confused","pump bolts are out but it wont come out","new one in. what about the tensioner","filled it, still a drop every hour"],
't_starter':["just clicks when i turn the key","single click not many","lights are bright","hit it with a hammer and it started lol","so new starter. auto. where is it even","cant reach the top bolt","got it out, new one looks a bit different","in and it grinds when starting"],
't_coilwire':["check engine flashing under load","p0302 and p0304","swapped coil 2 and 5 now its p0305 and p0304","so 2 was bad right","4 also? swapped that too, stays on 4","plug 4 has oil on it","valve cover then? which side","did it all, light still on but runs perfect"],
't_soft':["rear end bounces over dips","shocks, 110k original","can i do them in my driveway without a compressor","rears first. top nuts in the trunk?","bottom bolt just spins","new ones in, sits higher on the left","fronts now, is it the same","spring is seated weird can i twist it while its on the car","torque everything please i lost track"],
't_sensor':["car dies at red lights, starts right back up","only when hot","no codes at all","cam sensor maybe? forum says so","which one is bank 1","swapped both, now p0340 is there","unplugged and plugged it again, still","before i did this it had no codes..."],
't_diffleak':["gear oil smell after driving","wet around the back of the diff","is it the cover or the axle side","left axle side i think","how to change that seal","axle is out the seal thing came with a stub","new seal in, how deep","filled how much, its the one with lsd","drips again but from the plug"],
't_ac':["ac was cold yesterday today warm","belt is there. compressor doesnt click","can i add a can from walmart","ok gauges show 30 and 30 engine off","so empty? where did it go","there is oily dirt on the condenser","replaced it. how much freon and oil","cold now but blows from the feet only"],
't_crash':["hit a curb hard sliding in rain","wheel points left when driving straight","tire is fine rim is bent a bit","drive it to the shop 10 miles?","lower arm looks ok, tie rod has a bend","doing tie rod outer only is ok?","how many threads","alignment guy says camber is off front left cant adjust","what else could be bent then"],
't_electric':["battery dead every 3 days","new battery already","alternator was tested good","how do i find what drains it","0.4 amps on my meter","pulled fuses, drops to 0.03 with one of the inside ones","label says audio or something","radio is aftermarket","ok unplugged it, still 0.35"],
't_overfill':["shop did an oil change yesterday, now smoke from exhaust","blue-ish","dipstick is like an inch over the top mark","can i just drive it down","ok how do i get some out","drained too much now its under the low mark","plug washer reused is that bad","level good now, still a bit of smoke"],
't_flywheel':["how long does a clutch last on these","mine grabs right at the top","6 speed with 95k, stock","shudders when cold only","do i need to resurface the flywheel or new","aftermarket single mass ok?","what else do i buy while its apart","bearing in the middle of the crank thing?","break in how"],
}
Q="""oil pressure sender where
power steering fluid type can i use atf
power steering pump pulley nut torque
hub bolts front torque
rear shock top nuts
stabilizer bar bracket rear bolts
fuel rail pressure at idle psi
fuel pump lock ring bolts tighten how much
idle air learn without scanner
thermostat housing bolt torque
radiator drain plug how tight
oil pan small bolts torque
upper oil pan bolts order
rear main seal how deep
pilot bushing size or depth
throwout bearing torque bolts
trans drain plug automatic torque
trans crossmember bolts automatic
propeller shaft center bolt
wheel stud press out how
brake bleeding order
abs bleeding needed?
clutch line bleed order
brake hose to caliper bolt front standard
parking brake shoe minimum
seat belt bolt torque
front seat bolts torque
steering column bolts
wiper arm nut
hood hinge nuts
spark plug heat range
plug gap can i change it
maf cleaning how
air filter part number or size
serpentine belts one or two and tension
belt squeals after washing the car
headlight aim how
fog light bulb number
turn signal bulb front
license plate bulb out
key fob battery type
tpms id register after new sensor
code p0021
p0031
p0051 vs p0031
p0138
p0174 only
p0365
p0506
p0550 again after new sensor
p0705 then no reverse
p0731
p0744
p1564 cruise
p1715
p2101
p2a03
u1010
b2190
airbag blink pattern meaning""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new6.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=901+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new6.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
