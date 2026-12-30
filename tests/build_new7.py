"""Set 7 (Dec 28, 2026): one unseen, vague question for every sheet. Sheet number | question."""
import json,glob,os,re
T="""001|clutch kit is here and im doing it saturday, what else do i need to buy and whats first
002|back pads look thin, how do i swap them
003|front brakes normal ones, pads and rotors, how do i do it
004|got the brembos, how do the pads come out
005|need the big intake top off, how
006|never changed the plugs, 110k. how hard and how tight
007|oil sweating at the edge of the valve cover drivers side
008|front shocks are shot, can i do it at home
009|want new shocks in the back
010|bushing torn on the front lower arm, how does the arm come out
011|alternators dead for sure, how do i get it out
012|starter tested bad, how do i get to it. stick
013|radiator tank is cracked, putting a new one in
014|coolant is brown, want to swap it and the thermostat too
015|serpentine belt is cracked how does it route and come off
016|first oil change on this thing, whats it take
017|front hub is growling, bearing time
018|rear bearing is bad left side, what comes off
019|window motor is burned out drivers door
020|fuel pump dead, where do i even get to it
021|front cover leaks at the bottom corner, need to reseal
101|one injector is bad, how do i change it
102|water pump leaks, im doing it myself
103|chain guides are worn, need to do all the chains
104|which sensor is the exhaust cam one and how does it come out
105|want to pull the throttle bodies and clean them
106|o2 sensor before the cat right side, how to change
107|swapping cats, what gaskets and how tight
108|header stud broke on the drivers side, how do i get the manifold off
109|bottom oil pan is dented, new one
110|the aluminum oil pan leaks, does the engine come out
111|oil behind the crank pulley
112|rear main leaks, trans is already out
113|how do i hook up a real oil gauge and what should it read
114|one of the two radiator fans dont spin
115|coolant drips but i cant find where from
116|how do i do a compression test on this
117|head gasket blown for sure, how big is this job
118|how do i check valve lash
119|air filters, how many and where
120|pcv valve location and how to test
121|whats the fuel pressure supposed to be and how do i measure it
122|gas pedal assembly swap
123|had the battery off, idles weird now, whats the procedure
124|coolant temp sensor where is it and how do i test it
125|knock sensor where is it on this motor
126|vtc solenoid test
127|where is the purge valve
128|heard about oil galley gaskets on these, how do i do them
129|motor mounts collapsed, how to change
130|pulling the engine, up or down and what do i unhook
131|spun a bearing, rebuilding the bottom end, what clearances
132|burns oil on startup, valve seals. can i do them in the car
133|bent valve, what are the seat and guide specs
134|gas gauge sender swap
135|dropping the gas tank
136|strut bar off to get to stuff, how tight does it go back
137|just hit 60k miles what should i do to it
138|ecu is bad supposedly, how do i swap it
141|change trans fluid 6 speed, what and how much
142|auto trans fluid check, theres no normal dipstick
143|rear diff fluid change
144|flush brake fluid whats the wheel order
145|clutch pedal is mushy, how do i bleed it
146|clutch master is leaking into the footwell
147|new caliper front right, how
148|rebuilding calipers with a seal kit
149|brake line to the front left hose is rusty
150|brake master swap, do i bench bleed it
151|how do i test the brake booster
152|brake lights stay on all the time
153|hand brake pulls up like 12 clicks
154|parking brake shoes, how do i change them
155|ebrake cable snapped
156|abs sensor rear left, replace
157|need to swap the abs pump thing
158|outer tie rod ends both sides
159|rack is leaking, take it out how
160|ps pump swap
161|steering fluid flush
162|steering column has play
163|front sway bar bushings
164|rear sway end links
165|front upper arm ball joint is loose
166|rear lower arm where the spring sits, how does it come off
167|rear upper arm replacement
168|cv boot ripped rear right
169|driveshaft out, what bolts and torque
170|diff leaks where the axle goes in
171|leak at the front of the diff where the driveshaft bolts
172|taking the whole diff out
173|dropping the rear subframe
174|alignment specs please, stock height
175|wheel torque and stud snapped
176|new tpms sensor, how do i register it
177|shifter feels sloppy 6 speed
178|leak at the tail of the 6 speed
179|3rd gear synchro is gone, rebuild it?
180|auto trans has to come out
181|auto shifter cable adjust
182|valve body or tcm on the auto, whats inside and how to swap
183|front crossmember off
191|new battery what size and what order
192|low beam is out, xenon i think
193|front turn signal bulb and side marker
194|tail light has water in it
195|front bumper cover off
196|rear bumper cover removal
197|fender liner is flapping
198|hood is not lined up
199|door card off without breaking clips
200|outside door handle broke
201|side mirror got smacked
202|window whistles at highway speed
203|rear hatch wont stay up
204|trunk wont latch on my roadster
205|front wiper arms wobble
206|back wiper doesnt move
207|washer sprays nothing but i hear a buzz
208|horn dead
209|heater fan only works on high or not at all
210|heater core leaking on the carpet passenger side
211|ac compressor seized
212|how much refrigerant and what oil does the ac take
213|condenser has a rock hole
214|evaporator leaks, how do i get at it
215|the flap motor under the dash clicks all the time
216|steering wheel swap, how do i get the airbag off safe
217|passenger airbag has a cracked cover
218|seat belt wont retract
219|driver seat rocks a bit when i brake
220|which fuse is for the cig lighter
221|where are the body computer and the under hood fuse computer
222|whole dash has to come out
223|center console off for the shifter
224|gauge cluster out
225|factory radio out for aftermarket
226|combo switch for lights is loose, how to change
227|lost a key, how do i get a new one going
228|convertible top wont move at all
229|soft top fabric replacement
230|gas door wont pop open
231|wet carpet after rain
232|windshield is cracked, can i replace it myself
233|clock is wrong and garage opener buttons programming
234|carpet out to dry
235|seat heater only warms the back part
301|turn key get nothing, lights work
302|cranks forever, no fire
303|red car light on dash flashing and wont start
304|dies when i come to a stop
305|takes 5 sec of cranking every morning
306|idle goes up and down 600 to 1200
307|how do i teach it to idle again, no scan tool
308|p0304 and shakes
309|bogs when i step on it from 2k
310|wont rev past like 2500, no power
311|pinging uphill in summer
312|pops through the exhaust when i let off
313|temp creeps up in traffic only
314|adding coolant every week, no puddle
315|oil pressure gauge drops low at hot idle
316|how do i pull codes with just the pedal
317|p0171 and p0174
318|p2135
319|p0335 came up
320|p0011 with no noise
321|p0327
322|p0420, cat dead?
323|p0455 but cap is tight
324|failed smog, monitors not ready
325|puff of blue smoke in the morning
326|oil spots, where do these usually leak
327|using a quart every 800 miles
328|ticking noise from the top
329|smells like gas when i park it
330|rotten egg smell after a hard drive
331|battery light on, drives fine
332|dead if i dont drive it 3 days
333|jumped it and it died again when i pulled the cables
334|whole car vibrates at a red light
335|12 mpg what gives
336|temp gauge never gets to the middle
351|squeaks when i brake light
352|pedal goes halfway before it bites
353|brake pedal is rock hard
354|steering wheel shakes when braking from 70
355|car dives left when i brake
356|red brake light flickers in corners
357|slip light and vdc off both on
358|ebrake doesnt hold on a hill
359|clunk over speed bumps up front
360|thud from the back when i shift
361|shakes at 65 smooth at 80
362|drone that gets louder with speed
363|steering is heavy when parking
364|groans when i turn the wheel at a stop
365|wanders all over the highway
366|inside of the rear tires is bald
367|rpm jumps but car doesnt in 5th
368|cant get into first, grinds reverse
369|chirp that goes away with clutch down
370|2nd gear crunches when cold
371|auto wont go in drive takes 5 seconds
372|auto slams 2 to 3
373|click when i pull off, from the back
374|whine from the back at 50 on coast
375|red drip in the middle of the car
376|tire light stays on, pressures are right
377|airbag light blinking
378|ac blows warm
379|no heat driver side
380|vents smell like old socks
381|can the climate control test itself
382|passenger window goes down but not up
383|remote stopped working, key works
384|alarm goes off at night for no reason
385|dome light wont shut off
386|one low beam and one brake light out
387|blinker clicks super fast
388|wipers stop in the middle of the glass
389|horn beeps by itself when turning
390|speedo stopped working
391|gas gauge says half and it ran out
392|trip computer thing shows dashes
393|constant beep when i open the door
394|steering wheel volume buttons dead
395|rear defrost only clears half
396|top stops halfway folding
397|hatch wont open with the button
398|rattle behind my head
399|sat 8 months in a garage, what before i start it
501|p0131
502|p0037
503|p0138
504|p0101
505|p0113
506|p0117
507|p0197
508|p0182
509|p0447
510|p0463
511|p0500
512|p0550
513|p0605
514|p0643
515|p0850
516|p1212
517|p050e
518|cruise wont set
519|p1805
520|u1001
521|p0744
522|p0705
523|p0710
524|p0731
525|p0745
526|c1101
527|c1110
528|c1143
529|c1704
530|b1049
531|got 5 codes at once, p0011 p0300 p0420 p0171 c1130
532|cuts out randomly for a second
533|new cat sensor and code came back next day
534|feels down on power, no lights
535|how do i check if a relay is good
536|lights dim and gauges twitch when i rev
537|previous owner put an alarm in, weird stuff happens
538|just bought it, seller says no codes ever
539|what should i write down when it acts up
550|weird noise, dont know from where, how do i narrow it down
401|jack put a dent in the sill, is that spot ok to lift
402|fuel sprayed on me when i cracked the line
403|kid pushed the brake pedal while caliper was hanging
404|did pads and pedal goes to the floor
405|piston wont push back in
406|caliper was hanging by its hose all night
407|got brake fluid on the new pads
408|it overheated once last month, runs fine now
409|started it after the oil change and light stayed on, forgot the filter
410|over torqued lugs with an impact, one spins
411|can i use two ratchet straps on the spring
412|airbag light after i took the seat out
413|steering wheel spun a couple times while the shaft was off
414|went way past torque on a valve cover bolt
415|snapped an exhaust stud flush
416|spark plug hole threads came out with the plug
417|bolt head is round on the caliper bracket
418|dropped a nut down the intake
419|got one bolt left, car is together
420|reused the old plenum gasket, ok?
421|rotor wont come off the hub
422|lock nut key is gone
423|ball joint wont separate
424|clutch pedal stays on the floor after the job
425|trans is an inch from the engine and wont go
426|idles at 1500 after i did plugs
427|cel on right after i did the intake
428|wont start after i changed the alternator
429|put coolant in the washer tank
430|oil is a half inch over full
431|mixed green and orange coolant
432|belt got soaked in coolant
433|window wont go up all the way since the battery was off
434|keys are in the car
435|battery dead and the battery is behind a locked hatch?
436|auto stuck in park
437|roadster roof stuck and its starting to rain
438|squeal since i did the front brakes
439|yellow engine light on steady, 300 mile trip tomorrow
440|how do i get it on a tow truck, its low
441|brakes are half apart and store closed, can i leave it like this
442|my kids play in the garage where the car is up
443|sparks flew when i hooked the battery up
444|chain jumped a tooth i think while i had it off
445|dropped the maf on concrete
446|battery acid on my hands
447|street was flooded, drove thru up to the doors
448|put diesel in
449|not sure i pulled the pin on the belt tensioner
450|slid into a curb, wheel sits funny"""
R=[l.split('|',1) for l in T.split('\n')]; n=[a for a,_ in R]
have=[os.path.basename(f)[:3] for f in glob.glob('E:/350zPRO/tools/sheets/*/*.txt')]
assert len(n)==len(set(n)); print(len(n),'sheets without question',sorted(set(have)-set(n)),'unknown',sorted(set(n)-set(have)))
old=set()
for f in glob.glob('E:/350zPRO/tests/*.json'):
    if 'new7' in f: continue
    try: old|={q['ask'].lower().strip() for q in json.load(open(f,encoding='utf-8')) if isinstance(q,dict) and 'ask' in q}
    except Exception: pass
dup=[q for _,q in R if q.lower().strip() in old]; print('asked before:',dup)
Q=[dict(id=7000+int(a),ask=q,kind='new7',answer='',must=[],pages=[],sheet=a) for a,q in R]
json.dump(Q,open('E:/350zPRO/tests/new7.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
