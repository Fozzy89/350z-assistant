# [BRC-22 to BRC-25] TROUBLE DIAGNOSIS — Active Test — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-22 to BRC-25 (BRC.pdf pages 22–25), parts group 00004, Revision: 2006 November. Part 3 of 3 of the topic “TROUBLE DIAGNOSIS”.

In this file: Active Test (BRC-22); Correct and Quick Diagnosis (BRC-23); Basic Inspection (BRC-23).

# [BRC-22] TROUBLE DIAGNOSIS [ABS] › Active Test — 2007 350Z service manual, Brake Control System

**CAUTION:**
• Do not perform active test while driving.
• Make sure to completely bleed air from the brake system.
• The ABS and brake warning lamps turn on during the active test.
**NOTE:**
• When the active test is conducted while depressing the pedal, the pedal depression amount will change, but this is normal.
• Approximately 10 seconds after the operation is begun, “TEST STOP” will be displayed.

# [BRC-22] TROUBLE DIAGNOSIS [ABS] › Active Test › TEST ITEM › Solenoid valve — 2007 350Z service manual, Brake Control System

**CAUTION:**
**The example shown is for the front right wheel. The procedure for the other wheels is the same as given below.**
For ABS solenoid valve, touch “UP”, “KEEP”, and “DOWN”.Then    use screen monitor to check that solenoid
valve operates as shown in the table below.

| Operation | ABS solenoid valve |  |  |
|---|---|---|---|
| Operation | UP | KEEP | DOWN |
| FR RH IN SOL | OFF | ON | ON |
| FR RH OUT SOL | OFF | OFF | ON* |

*: ON for 1 to 2 seconds after the touch, and then OFF

# [BRC-22] TROUBLE DIAGNOSIS [ABS] › Active Test › ABS Motor — 2007 350Z service manual, Brake Control System

Touch “ON”, “OFF” on the display screen and make sure the ABS motor relay is operating as shown in the table below.

| Operation | ON | OFF |
|---|---|---|
| MOTOR RELAY | ON | OFF |
| ACTUATOR RLY | ON | ON |

# [BRC-23] TROUBLE DIAGNOSIS [ABS] › Correct and Quick Diagnosis › DIAGNOSIS PRECAUTIONS — 2007 350Z service manual, Brake Control System

• Before performing the trouble diagnosis, always read the general information (GI) to confirm the general precautions. Refer to GI-3, "General Precautions" .
• After completing service, always erase the self-diagnosis results. Refer to BRC-19, "HOW TO ERASE SELF-DIAGNOSIS RESULTS" .
• When inspection of the continuity or voltage between units is performed, check connector terminals for disconnection, looseness, bend, or collapse. If any non-standard condition is detected, repair or replace applicable part.
• Intermittent errors may be caused by a poor connection in the harness, connector, or terminal. Move harnesses, harness connectors, or terminals by hand to make sure all connections are solid and undamaged.
• If a circuit tester is used for the check, be careful not to forcibly extend any connector terminal.
• ABS is a system that uses electronic control to perform brake control and engine power control. Therefore, phenomena like those shown in the following table may occur, but this is because the system is working normally.

# [BRC-23] TROUBLE DIAGNOSIS [ABS] › Correct and Quick Diagnosis › DIAGNOSIS PRECAUTIONS (continued) — 2007 350Z service manual, Brake Control System

| Symptom | Symptom description | Result |
|---|---|---|
| Motor operation noise | This is the sound of the motor operating inside ABS actuator, and there may be some low sounds while the ABS is operating. | Normal |
| Motor operation noise | Just after the engine starts, the motor operating noise may be heard. This is a normal status of the system operation check. | Normal |
| System operation check noise | When the engine is started, you may barely be able to hear a slight thudding sound from the engine room, but this sound is made by the system operation check and is normal. | Normal |
| ABS operation (longer stopping distance) | Stopping distance may be longer for vehicles with ABS when the vehicle drives on rough or snow-covered roads. Use lower speeds when driving on these kinds of roads. | Normal |

# [BRC-23] TROUBLE DIAGNOSIS [ABS] › Correct and Quick Diagnosis › ABS WARNING LAMP ON/OFF TIMING — 2007 350Z service manual, Brake Control System

×: ON –: OFF

| Condition | ABS warning lamp | Remarks |
|---|---|---|
| Ignition switch OFF | — | — |
| For approximately “1” second after ignition switch ON | × | — |
| After approximately “1” second after ignition switch ON. (When system is normal) | — | Turns off 2 second after engine start |
| ABS error | × | When there is an ABS actuator and electric unit error (power or ground error) |

# [BRC-23] TROUBLE DIAGNOSIS [ABS] › Basic Inspection › BRAKE FLUID AMOUNT, LEAKS, AND BRAKE PADS INSPECTION — 2007 350Z service manual, Brake Control System

1. Check fluid level in the brake reservoir tank. If fluid level is low, refill the brake fluid.
2. Check brake tubes or hoses and around ABS actuator for leaks. If there is leaking or oozing fluid, check following items.
    • If ABS actuator connection is loose, tighten the piping to the specified torque and re-conduct the leak inspection to make sure there are no leaks.
    • If there is damage to the connection flare nut or ABS actuator screw, replace the damaged part and re-conduct the leak inspection to make sure there are no leaks.
    • When there is fluid leaking or oozing from a part other than ABS actuator connection, if the fluid is just oozing out, use a clean cloth to wipe off the oozing fluid and re-check for leaks. If fluid is still oozing out, replace the damaged part.
    • When there is fluid leaking or oozing at ABS actuator, if the fluid is just oozing out, use a clean cloth to wipe off the oozing fluid and re-check for leaks. If fluid is still oozing out, replace ABS actuator body.
      **CAUTION:**
      **ABS actuator and electric unit (control unit) cannot be disassembled.**
3. Check brake pad degree of wear. Refer to BR-26, "PAD WEAR INSPECTION"  in “Front Disc Brake” and BR-39, "PAD WEAR INSPECTION"  in “Rear Disc Brake”.

# [BRC-24] TROUBLE DIAGNOSIS [ABS] › Basic Inspection › POWER SYSTEM TERMINAL LOOSENESS AND BATTERY INSPECTION — 2007 350Z service manual, Brake Control System

Make sure the battery positive cable, negative cable and ground connection are not loose. In addition, check the battery voltage to make sure it has not dropped.
**ABS WARNING LAMP INSPECTION**
1. Make sure ABS warning lamp turned on approximately 1 second when the ignition switch is turned ON. Check CAN communications. Refer to BRC-31, "CAN Communication System" .
2. Make sure lamp turns off approximately 1 second after the ignition switch is turned on. If the lamp does not turn off, conduct self-diagnosis.
3. Make sure ABS warning lamp turn off 2 seconds after the engine is started. If ABS warning lamp has not turned off 10 seconds after the engine has been started, conduct self-diagnosis of the ABS actuator and electric unit.
4. After conducting the self-diagnosis, be sure to erase the error memory. Refer to BRC-19, "HOW TO ERASE SELF-DIAGNOSIS RESULTS"
