"""Fresh set 2 (Dec 27, 2026, afternoon): written before reading any sheet for them. No expected answers: judges look them up."""
import json
C={
'm_alternator':["battery light came on while driving","its 12.1 with the engine running","belt looks fine and its tight","so alternator. how do i get it out","its out. is there a fuse or something i shouldve checked first lol","new one is in, torques","battery light still on"],
'm_coolantloss':["coolant keeps going down but i see no leak anywhere","about half a liter every 2 weeks","no smoke, oil looks normal","heater smells sweet sometimes","carpet passenger side is damp","can i just bypass it for now","how long does the real repair take and whats involved"],
'm_rearbrakes':["doing rear pads and rotors today. standard brakes","first side is apart. piston wont go back in","ok its in. rotor is stuck on tho","got it off with a hammer","new rotor and pads on, torques","other side the bleeder snapped off","pedal goes to the floor now"],
'm_oilleak':["oil spot under the car every morning","front left of the engine if i stand in front of it","looks like it comes from up high","valve cover?","ok which one first and do i need new gaskets for anything else","covers off, how clean does it have to be","sealer anywhere or dry","torque and order","its done but now it smells burnt when hot"],
'm_top':["roadster top stopped halfway","motor hums","can i close it by hand","ok its closed. how do i find out whats broken","switch under the storage lid was unplugged!!","top works but the storage lid light stays on"],
'm_key':["bought a used key on ebay will it work","ok so what do i need to get a key programmed","red light blinks when the car is off is that bad","lost my only key now what","dealer says new computer needed is that true"],
'm_knock':["knocking noise from the engine","only cold start goes away after a few seconds","now its also there when hot at 2000 rpm","oil is full","it gets louder when i rev","can i drive it to a shop 5 miles","what would they check first"],
'm_atfluid':["automatic. shifts hard from 1 to 2","fluid was never changed 110k miles","how do i check the level theres no dipstick","ok and how do i change it","only 4 liters came out is that all","what fluid i have dexron 6 here","filled it. how hot does it have to be for the check","still shifts hard"],
'm_lowering':["want to put lowering springs on, rear first","is the rear spring separate from the shock","car is up wheels off, next","lower link bolt is out, spring is loose","new spring in. torque for that link","why does the car have to be on the ground for that","do i need camber arms"],
'm_cat':["p0420","car runs fine tho","someone before me put test pipes on i think","how can i tell","can i clear it and pass smog","if i put stock cats back what else do i need","bolts are rusted solid"],
'm_mixed':["quick one whats the lug nut torque","and oil capacity","my brake light on the dash is on btw","fluid is at min","pads are like 3mm","is it safe to go to work tomorrow","ok ordering pads. anything else to order with it","last thing how often do i change brake fluid"],
'm_starter':["click click click no start","battery is new","jumped it, same","starter then. where is it even","6 speed, how do i get to it","bolts are out but it wont drop","new one in, torque, and which wire goes where","starts but makes a grinding noise after it starts"],
}
Q="""headlight on the left is purple and dim now
how do i reset the maintenance thing on the dash
what size is the axle nut and torque
rear diff mount bolts torque
tie rod end play limit
what refrigerant amount
fuel pressure should be what at idle
my speedometer jumps around
back window defroster only works on half the lines
seat belt light stays on with belt in
power seat doesnt move forward
how do i remove the center console
glove box wont stay closed
key wont turn in the ignition
steering wheel shakes when braking
compression numbers for this engine and how far apart can they be
valve clearance cold intake and exhaust
timing chain cover sealant how thick and how long do i have
crank bearing clearance
head bolt torque sequence
flywheel bolts torque
clutch pedal height and free play
clutch fluid what kind and how do i bleed it
driveshaft bolts can i reuse them
manual trans oil how much and what kind
how do i know if i have the limited slip
tire pressure light blinks then stays on
what does p0300 mean when only at idle
p2135 what now
p0507 idle high
vdc off and slip lights both on
car dies when i stop at a light
smells like rotten eggs
squeal on cold start for 2 seconds
thermostat opens at what temp
radiator cap pressure
can i use tap water in the coolant
how do i jump start it right
where do i put the jack on this car
where are the jack stands supposed to go
wheel bolt pattern and can i use spacers
oil filter part number
cabin filter where is it
battery size and how to not lose radio presets
passenger airbag off light is on
door wont open from the inside
mirror glass replacement
washer pump runs but nothing comes out
engine shakes only in drive while stopped
exhaust manifold nuts torque
can i drive with one bad coil
o2 sensor torque and do i need antiseize
gas door wont open
i hit a curb and now the wheel is crooked
i put 6 liters of oil in it
spark plug broke off in the head
mouse chewed a wire near the engine
transmission pops out of 3rd
what happens if i skip the crush washer
subwoofer rattle behind the seat""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=501+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
