# [BL-151] Fault finding, part 1 of 3: Security light stays on and the engine will not start (immobilizer, NVIS/NATS) — what the light means and the easy fixes — symptom, causes and checks

Everyday words: security light on, key not recognized, immobilizer, red key light, car wont start new key, spare key works, chip key.
- Normal: the security light blinks with the key OFF or in ACC, and goes out with the key ON [BL-151]. Blinking while parked is not a fault
- Steady ON with the key ON: the car does not accept the key and the engine cannot start [BL-151]
1. Take every other chip key, car key, key card and tag off the ring and hold only the 350Z key. Other chips near the key can block it [known issues]
2. Unplug add-on electronics near the ignition switch: phone chargers, remote starter, alarm [known issues]
3. Turn the key OFF, take it out, put it back in, and try again [known issues]
4. Try another key that belongs to this car. It starts: the first key's chip has failed or is not registered [BL-160]
5. Neither key works: stop trying again and again. Five or more start attempts in a row with a key it does not accept put the system in lock mode (P1610) [BL-155]
6. Battery weak or just jumped: charge it and try again before blaming the key (general advice, not from the manual)
7. Light normal but no start: the immobilizer is not the cause. Engine spins: sheet Cranks but no start. Engine silent: sheet No crank

# [BL-165] Fault finding, part 2 of 3: Security light stays on and the engine will not start (immobilizer, NVIS/NATS) — get out of lock mode P1610 without a scan tool — symptom, causes and checks

Everyday words: security light on, key not recognized, immobilizer, red key light, car wont start new key, spare key works, chip key.
- Smell of gas not explained: NOT now, key ON runs the fuel pump. Find the leak first, sheet Fuel smell (general advice, not from the manual)
1. Use a key that is registered to this car. Key OFF [BL-165]
2. Turn the key to ON, do not start, wait 5 seconds [BL-165]
3. Turn the key to OFF, wait 5 seconds [BL-165]
4. Do ON and OFF again until you have done three cycles in total [BL-165]
5. Start the engine. It starts: the lock is gone [BL-165]
6. It does not start: the system must be set up again (initialized) with the Nissan scan tool (CONSULT) [BL-165]. Bring all your keys, all must be registered again [BL-154]
7. New engine computer (ECM), brand new and never used: use the old registered key, key ON at least 5 seconds, then OFF, then start. The computers pair by themselves [BL-152]
8. Used engine computer, used body computer (BCM) or an extra key: only with the scan tool [BL-152]. A maximum of five keys can be registered [BL-151]

# [EC-63] Fault finding, part 3 of 3: Security light stays on and the engine will not start (immobilizer, NVIS/NATS) — the codes and what to test — symptom, causes and checks

Everyday words: security light on, key not recognized, immobilizer, red key light, car wont start new key, spare key works, chip key.
- Read the engine codes with a scan tool or with the pedal method (sheet Read codes) [EC-63]
1. Other engine codes stored together with P1610 to P1615: work on the other codes first [BL-155]
2. P1610: lock mode, see the part above [BL-165]
3. P1612: the engine computer and the body computer (BCM) do not talk. Check fuse No. 18 (10A) inside the car and the 40A fusible link F in the engine bay [BL-158]
4. P1612, fuses good: BCM plug M91, terminals 42 and 55 to ground: both battery voltage [BL-158]
5. P1612, power good: M91 terminal 52 to ground must have continuity [BL-159]
6. P1614: no signal from the key. Check that the reader ring around the ignition lock (NATS antenna amp) sits right, then try another registered key [BL-160]
7. P1614, other key fails too: reader plug M28, meter from terminal 1 to ground just after key ON: approx. 5V for 3 seconds [BL-160]
8. P1615: the key is read but its number is not accepted: unregistered key, then the BCM [BL-159], or another chip near the key [known issues]
9. P1611: the engine computer and the body computer do not match. The system must be initialized with the scan tool [BL-155]
10. Security light never comes on at all, not even blinking: fuse No. 19 (10A) inside the car, then the lamp [BL-163]
