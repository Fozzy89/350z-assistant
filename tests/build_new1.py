"""Fresh set 1 (Dec 27, 2026): topics no earlier test used. No expected answers on purpose: judges look them up in the manual."""
import json
C={
'n_struts':["im doing front struts this weekend never done it before. what do i need","car is on stands both front wheels off","ok shock is out of the car with the spring on it. can i just undo the top nut","borrowed a compressor from the parts store. spring is squeezed, go on","new shock is in the spring. how do i know the spring sits right","its back in the car, tighten everything now?","list me every torque for this","drove it, now it pulls a bit to the right and steering wheel is off center"],
'n_injector':["cylinder 3 injector is dead, tested it with a spare. how do i swap it","does the plenum have to come off for that","fuel pressure, how do i get rid of it. there is no valve on the rail","ok pressure is off, plenum is off. next","smells like gas now and a little dripped in the valley","new injector in, the o rings look the same both ends does it matter","rail is on. torque and what order","cranks but wont start now"],
'n_radiator':["radiator has a crack in the plastic tank. can i do that myself in a day","automatic btw","how do i drain it","fans and shroud out now?","radiator is out. dropped one of the rubber mounts and dont see it","new one is in, fill it up now?","is there anything with the trans fluid i need to do since the lines were off"],
'n_steeringrack':["power steering fluid leaking from the rack boot drivers side. bad?","so i need a rack. how big of a job","wheels straight, steering wheel tied. go","lines are off, rack bolts are out but it wont come out","new rack in. torques","forgot to count the threads on the tie rods when i swapped them","steering wheel is a quarter turn off now and theres a light on"],
'n_window':["passenger window went down and wont come back up","i can hear the motor click","ok door panel off how","broke two of the clips, matter?","regulator and motor out. the glass is just taped up","new one in, now the window goes up but doesnt drop when i open the door","while im here the door lock on that side only works sometimes"],
'n_evap':["code p0455 what is it","cap clicks. its an old cap tho","cleared it came back after 3 days","also have p0441 now","what can i test with only a multimeter","valve clicks when i put 12v on it","gas pump keeps clicking off when i fill up since a while, same thing?"],
'n_diff':["whine from the back at 50 to 60 gets louder when i let off the gas","how do i know its the diff not the wheel bearings","diff fluid has silver paste on the magnet","left side is wet where the axle goes in","ok doing the seal. do i have to take the whole diff out","seal is in, axle back in. torques please","how much oil goes in and how do i know its full"],
'n_ac':["ac blows cold for 10 min then warm","fan in the front is running when ac is on","gauges say 30 low 300 high at idle","can i just add a can of refrigerant","someone put uv dye in and its glowing at the compressor front","so new compressor. can i take the lines off at home","how much oil goes in the new one","belt back on, which way does it go around"],
'n_parkedbrake':["handbrake doesnt hold on my driveway anymore","9 clicks","rear pads are new tho","adjusted it at the lever still weak","took the rotor off theres shoes in there, how thin is too thin","lining is oily on the right one","ok fixed the leak and got new shoes. put together order","all done anything before i drive"],
'n_returns':["hey im gonna do plugs and the plenum gasket and maybe the pcv valve in one go","6 speed 2007 coupe. plenum is off","kid needs me gotta stop here. what do i do so nothing falls in","ok back its been 3 days where were we","plugs are in, 20 ft lbs right","dropped a washer i think it went in the intake port on the left","found it with a magnet!! continue","all together started it and it idles at 1500","still 1500 after the relearn"],
'n_shudder':["car shakes at 70 mph","new tires 2 weeks ago","shakes in the seat not the wheel","only when im on the gas","driveshaft? how do i check it","theres play in the back joint","can i replace just the joint","torque for the bolts and do they need to be new"],
'n_wrong':["my friend told me the 350z has a timing belt i should change at 60k","he also said use 0w20 oil","and gl5 in the transmission is fine he has done it for years","ok what about dot 5 brake fluid i have a bottle here","already put it in the reservoir","didnt press the pedal yet","good. what else do people get wrong with this car"],
}
Q="""horn doesnt work at all where do i start
gas gauge drops to empty when its half full
how do i change the bulb in the third brake light
wipers stopped mid windshield
rear wheel bearing hub bolts torque
how much play is ok in a front wheel bearing
transmission crossmember bolts torque 6 speed
engine mount nut torque
how thick is the clutch disc supposed to be or how do i measure if its worn
cruise control wont set
radio works but no sound from left door
brake booster test how
front hub bolts to the knuckle torque
abs sensor bolt torque front
sway bar end link nut
rear shock lower bolt
rear toe adjusting bolt torque and does the car need to sit on the ground
what gap is ok on the piston rings
camshaft end play limit
valve spring free length
water pump bolts torque
water in the passenger footwell after rain
trunk wont open with the button, coupe
trunk of the roadster wont open and battery is dead
where is the cabin fuse box and which fuse is the cigarette lighter
battery drains overnight how do i find it
what does U1000 mean
P1212 with the slip light on
P0705 automatic
p2a00
p0113 after i put in a new air filter
c1143 after alignment
code B1129 airbag light after i took the seat out
which way does the cv boot clamp go and how much grease
how many threads should show on the tie rod
can i tow it on a dolly, 6 speed
jumping the car which cable first
i put the battery in backwards for a second
torqued the oil filter super tight cant get it off
lug nut is rounded off
wheel stud snapped
exhaust smells like rotten eggs
engine pings when i floor it on 87 octane
blinker is fast on one side
smoke from the brake on the front left after driving
car wont shift out of park battery is good
key fob range is like 2 feet now
rear defroster lines one doesnt work can i fix it
speed sensor for the speedometer where is it on the manual
what is the oil temp supposed to be at
how do i set the clock
steering is heavy when its cold only
drained the diff before checking the fill plug and now fill plug wont come out
i drove 2 miles with the oil cap off
forgot to put the new crush washer on the drain plug
engine cover bolts torque
hood wont open cable feels loose
which spark plug does nissan say and can i use iridium from ngk
front bumper bolts are missing where do they go
is it ok to run it without the undertray""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new1.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=401+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new1.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
