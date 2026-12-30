"""Fresh set 4 (Dec 27, 2026, 7:15 PM): unseen, no expected answers. Long repairs on new topics."""
import json
C={
'r_clutch':["clutch is slipping bad, want to do it myself in the garage on stands","6 speed. what should i buy besides the clutch kit","ok stands are in, exhaust and driveshaft are off. next","starter is out. top bolts on the gearbox are impossible to reach","gearbox is down. flywheel has blue spots","flywheel off, there is oil on the back of the engine","seal is in. flywheel and pressure plate torques and order","gearbox wont go the last inch","its in. what do i have to check before i drive"],
'r_headgasket':["overheated last week, now it bubbles in the reservoir","no codes. oil looks normal","so how do i prove its the head gasket","both cylinders 4 and 6 low","can i do only that side","head is off, how do i check if its warped","0.05 mm in the middle","head bolts, can i use the old ones","cams are back in and the chain is on, what now"],
'r_thermostat':["temp gauge never gets to the middle","mostly on the highway","thermostat then. how do i do it","drained it, housing is off, old one had the little valve on top","filled up again but gauge goes up fast now","turned it off. can i open the cap","good now. how much coolant should have gone in total"],
'r_axle':["click click when i turn out of my driveway, from the back","there is grease all over the inside of the rear wheel","can i just put a new boot on","ill do the whole axle. which nut first","axle nut is super tight and the wheel spins","axle is stuck in the hub","new axle in. torques","small oil leak at the diff now where the axle goes in"],
'r_fuelpump':["cranks fine but wont start since this morning","i dont hear the pump humming","fuse looks good","how do i check the pump gets power","12 volts there, pump silent. how do i get it out","fuel smell inside the car now, is that ok","new pump in, starts but fuel gauge is on empty"],
'r_brakemaster':["brake pedal slowly sinks when i hold it","no leak at the wheels","master cylinder? how do i know its not the booster","ok swapping it. what comes off","brake fluid dripped on the fender","new one is on. which wheel do i bleed first","pedal is still soft after 2 bottles","abs light is on since i unplugged stuff"],
'r_valvecover':["burning oil smell when i stop","smoke from the right side of the engine","valve cover?","ok what comes off to get to it, right side","one bolt snapped off in the head","cover back on, order and torque","do i need the relearn thing after this","still smells a little after 20 miles"],
'r_overheatroad':["temp gauge is in the red right now on the highway","pulled over. steam coming from the hood","waited 10 min can i open it now","there is a split in the upper hose","i have tape and a bottle of water","drove 5 miles home gauge was ok. what do i do tomorrow","new hose on, how do i get the air out","how do i know i didnt hurt the engine"],
'r_chain':["rattle at the front of the engine on cold start for about 3 seconds","been getting longer. 120k miles","chain tensioner?","i want to do it. how big of a job is this","front cover is off, where do the marks go","colored links dont line up after i turned it","tensioner pin is still in is that right","cover sealed, when can i add oil and start"],
'r_nostartcold':["wont start when its cold outside, 20 degrees","it cranks slow","battery is 4 years old, reads 12.2","jumped it, runs. drive it to charge?","next morning same thing","new battery in. windows act weird and idle is high","anything else i lost by unplugging it"],
'r_swaybar':["clunk in the front over small bumps","sway bar links?","how do i check without buying stuff","left one is loose. torque for the new one","stud spins when i tighten the nut","done, still clunks when i brake","lower arm bushing is cracked. what now","does it need alignment after"],
'r_gallery':["oil light flickers at idle when hot","oil level is good","how do i measure pressure","9 psi at idle hot","everyone says gallery gaskets on these","can i keep driving with thicker oil till i have money","what comes off for that job","bearings, should i look at them while im there"],
}
Q="""upper intake collector gasket reuse?
throttle body bolts torque
fuel rail bolts torque and order
exhaust cam cap bolt torque
oil pump bolts torque
piston ring direction
crank pulley bolt can i reuse it
oil jet bolts torque
water outlet bolts torque
radiator hose clamp position
how much coolant total
brake fluid which dot
front rotor minimum thickness
rear pad minimum
abs unit bolts torque
brake pedal height
handbrake how many clicks
steering lock to lock pump pressure
rack mounting bolts torque
rear knuckle to lower link bolt
front shock top nut torque
upper arm bolts front torque
diff oil how much
diff backlash number
driveshaft runout limit
gearbox weight or how do i lift it down safely
automatic fluid which one can i use dexron
automatic fluid level check how
p0705 no start in park
p0171 and p0174 together
p0420 only one bank
p0101
p0117
p0327
p0441
p0500
p0605
p1610 or nats light blinking
c1109
b1xxx how do i read airbag codes without a tool
engine revs up by itself at idle
engine cuts out at full throttle
black smoke when i step on it
oil in the air intake tube
oil use 1 quart per 1000 miles ok?
ticking that goes away when warm
whistle from the engine at idle
windshield washer sprays only on one side
low beams both out high beams work
brake lights stay on
dash lights dim by themselves
one speaker crackles
seat heater dead driver side
ac compressor clicks on and off fast
water dripping under the car after ac
roadster top leaks at the header
key stuck in ignition
alarm goes off by itself at night
i overtightened the drain plug and it stripped
i mixed green and blue coolant""".split('\n')
json.dump([dict(id=k,title=k,turns=[dict(say=s,want='',must=[]) for s in v]) for k,v in C.items()],open('tests/repairs_new4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([dict(id=701+i,kind='wide',ask=q,answer='',must=[],pages=[]) for i,q in enumerate(Q)],open('tests/new4.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(C),'chats',sum(map(len,C.values())),'messages',len(Q),'questions')
