# [WT-11] Fault finding, part 1 of 3: Tire pressure warning light (TPMS) on or flashing — on or flashing, what to do — symptom, causes and checks

Everyday words: TPMS light on, tire light blinking, low tire light won't go off, tire light after new wheels, tire sensor battery dead, tire light in the cold.
1. Light ON steady: a tire is below 190 kPa (1.90 kg/cm², 28 psi) [WT-11]. Slow down, stop where it is safe and look at the tires (general advice, not from the manual)
2. Set all four, cold, to 240 kPa (2.4 kg/cm², 35 psi) [WT-39]. The light should go out during a short drive (general advice, not from the manual)
3. First cold days: the pressure falls with the temperature. Fill up, no fault (general advice, not from the manual)
4. One tire loses air again: nail, valve, rim edge, or a cracked wheel. Soapy water shows bubbles (general advice, not from the manual). Cracked wheels are known on this car [known issues]
5. Light flashes 1 minute, then stays ON: fault in the system, not low air [WT-11]. Most often one dead or unregistered SENSOR. "Blinks, then stays on": ask him if it blinks a full minute or just a few times, see the next part. Do not unplug the BCM as a test
6. Fault right after new wheels, a wheel swap, a new sensor or a new body computer (BCM): the sensors must be registered [WT-3]
7. Other wheels without sensors: the light stays on [known issues]. Then check the pressures by hand every month (general advice, not from the manual)
8. Old car, original sensors: the battery inside the sensor is empty after about ten years and the whole sensor is replaced (general advice, not from the manual)

# [WT-27] Fault finding, part 2 of 3: Tire pressure warning light (TPMS) on or flashing — which wheel, without a scan tool — symptom, causes and checks

Everyday words: TPMS light on, tire light blinking, low tire light won't go off, tire light after new wheels, tire sensor battery dead, tire light in the cold.
- Ignition ON, engine off, watch the light [WT-27]:
1. On, then off after 1 second: all sensors work, system OK [WT-27]
2. Blinks 1 time: front left sensor is not awake. 2 times: front right. 3 times: rear right. 4 times: rear left. Several wheels: the patterns come one after the other [WT-27] [WT-28]
3. 2 seconds on, 0.2 seconds off, again and again: none is awake. New sensors must be woken with the activation tool [WT-27] [WT-22]
4. Stays on: low tire, or a fault in the system, or the meter fuse or the BCM plug is out [WT-28]
5. Longer way: join the terminal of the tire pressure check connector to ground, ignition ON; the light blinks a two-digit code [WT-26]

# [WT-26] Fault finding, part 3 of 3: Tire pressure warning light (TPMS) on or flashing — blink codes and repair — symptom, causes and checks

Everyday words: TPMS light on, tire light blinking, low tire light won't go off, tire light after new wheels, tire sensor battery dead, tire light in the cold.
- Codes per wheel, always in the order front left, front right, rear right, rear left [WT-26]
1. 15, 16, 17, 18: that tire is at 190 kPa (28 psi) or less [WT-26]
2. 21, 22, 23, 24: no data from that sensor [WT-26]
3. 31 to 34: checksum error; 35 to 38: pressure data error; 41 to 44: function code error of that sensor [WT-26]
4. 45, 46, 47, 48: battery of that sensor low [WT-26]
5. 52: speed signal [WT-26]
6. Clear the memory first (scan tool), ignition OFF, start the engine. Light still on: register all sensors [WT-33]
7. Still a code for one wheel: replace that sensor, a tire shop job, then register it. See the sheet Tire pressure sensors
8. All four wheels silent: look at the remote key receiver behind the lower passenger dash; it also receives the tire signals [WT-10]. Does the key remote still work?
