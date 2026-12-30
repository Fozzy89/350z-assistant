# [SC-16] Fault finding, part 1 of 3: Hard to start cold, hard to start hot, or long cranking before it fires — all hard starts: do these first — symptom, causes and checks

Everyday words: hard to start after filling the tank, restart after a gas stop, long crank, takes ages to start, hard start cold, hard start hot, cranks a long time, starts on second try, hard starting in the morning.
1. Does it crank slowly? Then test battery and starter first: at least 9.9 V while cranking at 1°C (34°F) or warmer, 9.5 V at 16 to 32°F [SC-16]. See the sheet No crank
2. Read the codes (sheet Read codes), also when the light is off. A first-time fault is stored without the light [EC-47]
3. Prime test: key ON, wait 2 seconds without starting, OFF, and do that three times, then start (general advice, not from the manual)
4. Starts better after priming: fuel pressure drains away while parked. Check the pressure and look for a leak or a dripping injector
5. No difference after priming: spark, sensors or air
6. Fuel pressure at idle: approx. 350 kPa (3.57 kg/cm², 51 psi) [EC-80]. Low: then job sheet Fuel pump
7. Spark plugs older than 105,000 miles (169,000 km) are due anyway [MA-8]; then job sheet Spark plugs
8. P0340 or P0345 with long cranking: the engine cannot find its cylinder order at start. A weak battery or starter can also set them [EC-395]
9. Check that the intake tubes are tight, the air filter is clean and both air flow sensors are plugged in: the manual puts the air flow sensors first for hard starts [EC-91]
10. Old fuel or low octane fuel is on the manual's list too [EC-92]: fill up with fresh premium

# [EC-228] Fault finding, part 2 of 3: Hard to start cold, hard to start hot, or long cranking before it fires — hard to start only when cold — symptom, causes and checks

Everyday words: hard to start after filling the tank, restart after a gas stop, long crank, takes ages to start, hard start cold, hard start hot, cranks a long time, starts on second try, hard starting in the morning.
1. Coolant temperature sensor: it tells the computer how much extra fuel a cold engine needs. Unplug it, cold, and measure: 2.37 - 2.63 kΩ at 20°C (68°F) [EC-228]
2. Still at 20°C (68°F) outside but the scan tool shows a hot engine: that sensor or its plug is bad (general advice, not from the manual)
3. Temperature sensor code P0117 or P0118: the computer guesses the temperature, and the radiator fans run all the time [EC-89]
4. Thin the battery's work: the oil must be 5W-30 as the manual says [MA-11]; thicker oil makes cold cranking slow
5. Dirty throttle bodies: remove the air ducts, look, clean [EC-569]; then the relearns in the sheet Idle relearn
6. White smoke and sweet smell at a cold start, with a level that keeps dropping: see the sheet Coolant loss
7. Rough for some seconds after a cold start, then smooth: note which cylinder codes come, and look for oil or coolant on that plug (general advice, not from the manual)

# [EC-436] Fault finding, part 3 of 3: Hard to start cold, hard to start hot, or long cranking before it fires — hard to start only when hot, or just after filling up — symptom, causes and checks

Everyday words: hard to start after filling the tank, restart after a gas stop, long crank, takes ages to start, hard start cold, hard start hot, cranks a long time, starts on second try, hard starting in the morning.
1. Starts badly right after refueling: the fuel vapor valve (EVAP purge valve) may be stuck open. Pull its hose off at the EVAP service port with the engine idling cold: no strong suction is normal at idle (general advice, not from the manual)
2. Purge valve on the bench: no power, no air passes; 12V on terminals 1 and 2, air passes [EC-436]. Air passes without power: replace it. See also the sheet EVAP codes
3. Strong fuel smell and it starts with the pedal on the floor: too much fuel in the engine, a dripping injector is possible [EC-334]
4. Let it sit hot and do the prime test from the first part. Better after priming: pressure leaks off in the pump or an injector (general advice, not from the manual)
5. Stops hot and will not restart until cool: test for spark and fuel while it is still hot, spark only with ALL steps of sheet Cranks but no start [EC-374]. The crankshaft sensor is a suspect that must be tested, not guessed (general advice, not from the manual)
6. Cranks slowly only when hot: starter or cable. Do the voltage drop tests in the sheet No crank while hot
7. Overheated lately: check compression. A cylinder below 981 kPa (10.0 kg/cm², 142 psi) is too low [EM-89]
