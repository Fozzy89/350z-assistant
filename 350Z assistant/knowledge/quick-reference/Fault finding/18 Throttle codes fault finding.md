# [EC-49] Fault finding, part 1 of 4: Throttle body and accelerator pedal codes, P2101, P2119, P2135, P2138, P0122, P0643 and others — what they mean and is it safe — symptom, causes and checks

Everyday words: P2101, P2119, P2135, P2138, P2122, P2127, P1233, P1238, P0123, P0222, electronic throttle, gas pedal sensor, throttle body code.
- Gas pedal sticks, car revs by itself: brake hard, neutral, STOP, then key OFF. No driving until it is found (general advice, not from the manual)
- Two throttle bodies: bank 1 right, bank 2 left. The computer cuts the power by itself. The light comes on at once [EC-49]
1. P1238 (bank 2), P2119 (bank 1): throttle body itself, spring or plate stuck [EC-580]. Do not drive
2. P1233 (bank 2), P2101 (bank 1): throttle does not follow the command: wiring or throttle body [EC-561]. It only creeps
3. P1236 (bank 2), P2118 (bank 1): throttle motor shorted: wiring or throttle body [EC-571]
4. P1290 (bank 2), P2100 (bank 1): no power from the throttle relay; P2103: relay stuck ON [EC-592]
5. P0122, P0123, P0222, P0223, P2135 (bank 1), P0227, P0228, P2132, P2133, P1239 (bank 2): throttle position sensor [EC-49] [EC-51]
6. P2122, P2123, P2127, P2128, P2138: accelerator pedal sensor [EC-51] [EC-52]
7. P1225, P1226 (bank 1), P1234, P1235 (bank 2): throttle closed position not learned, no light [EC-51]
- Weak pedal: only creep off the road. Sheet Limp mode

# [EC-229] Fault finding, part 2 of 4: Throttle body and accelerator pedal codes, P2101, P2119, P2135, P2138, P0122, P0643 and others — checks, easy ones first — symptom, causes and checks

Everyday words: P2101, P2119, P2135, P2138, P2122, P2127, P1233, P1238, P0123, P0222, electronic throttle, gas pedal sensor, throttle body code.
1. P0643 is there too: fix that first [EC-229]. It means one shorted sensor pulls the shared supply down: pedal, throttle, cam sensor bank 1, exhaust cam sensor bank 1 or power steering pressure sensor [EC-514]. P2101 or P1233 together with P1238, P2119, P1290 or P2100: do those others first [EC-561]
2. Came after work on plenum, ducts or battery: key OFF, throttle plugs and pedal plug firmly seated? Clear the code, do sheet Idle relearn (general advice, not from the manual)
3. Battery and charging: sheet Battery light
4. Body grounds: loosen and retighten E17, E43 and B102, or F152 instead of B102 on cars without VDC, navigation and phone [EC-235]
5. Key OFF, air ducts off: anything stuck or dirt between plate and housing? Take it out and clean [EC-569]
6. P1290 or P2100: the 15A fuse for the throttle relay [EC-598], number 87 in the IPDM [PG-8]

# [EC-570] Fault finding, part 3 of 4: Throttle body and accelerator pedal codes, P2101, P2119, P2135, P2138, P0122, P0643 and others — checks with a multimeter or scan tool — symptom, causes and checks

Everyday words: P2101, P2119, P2135, P2138, P2122, P2127, P1233, P1238, P0123, P0222, electronic throttle, gas pedal sensor, throttle body code.
7. P2101, P1233, P2118, P1236: throttle body unplugged, measure motor pins 1 and 2: about 1 - 15 Ω at 25 °C (77°F) [EC-570]
8. Throttle signals on a scan tool, key ON, engine off, in 1st gear or D: more than 0.36V with the pedal up, less than 4.75V pressed down [EC-582]
9. Pedal signals on a scan tool: sensor 1 from 0.5 - 1.0V up to 4.0 - 4.8V, sensor 2 from 0.3 - 1.2V up to 3.9 - 4.8V, smooth without jumps [EC-633]

# [EC-49] Fault finding, part 4 of 4: Throttle body and accelerator pedal codes, P2101, P2119, P2135, P2138, P0122, P0643 and others — which part to replace and the relearn — symptom, causes and checks

Everyday words: P2101, P2119, P2135, P2138, P2122, P2127, P1233, P1238, P0123, P0222, electronic throttle, gas pedal sensor, throttle body code.
- P2135 = bank 1, RIGHT throttle body; P1239 = the same fault on bank 2, LEFT [EC-49] [EC-51]. Weak pedal: only creep off the road
- The relearns need NO scan tool, key and pedal are enough [EC-77] [EC-78] [EC-79]: sheet Idle relearn
1. P1238 or P2119 with nothing stuck in the throttle: the manual replaces the throttle body [EC-581]
2. Bad motor or throttle sensor: the whole throttle body too [EC-570] [EC-237]. Job sheet MAF sensors and throttle bodies
3. Pedal code: BEFORE a new pedal, plug off, key ON: pedal sensor terminals 6 and 4 to ground about 5V each [EC-655]. No 5V: wire, or another sensor on the same supply pulls it down. 5V good and signal wrong: the whole accelerator pedal assembly [EC-639]
4. After a new throttle body: throttle closed position learning, then idle air volume learning [EC-237]
5. After a new pedal: pedal released learning first, then the same two [EC-639]. All steps in the sheet Idle relearn
6. Wiring checks good and the fuse good with P1290, P2100 or P2103: the relay sits inside the IPDM (relay box in the engine bay), which is replaced as a unit [EC-599]
7. Only P1225, P1226, P1234 or P1235: clean the throttle and do the relearn before buying anything (general advice, not from the manual)
8. Last: clear the codes, start, test the pedal in neutral, then drive carefully
