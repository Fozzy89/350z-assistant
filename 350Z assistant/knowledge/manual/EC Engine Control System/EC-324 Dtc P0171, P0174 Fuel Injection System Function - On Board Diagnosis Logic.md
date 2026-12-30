# [EC-324 to EC-329] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION — On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-324 to EC-329 (EC.pdf pages 324–329), parts group 16600, Revision: 2006 November. Part 1 of 2 of the topic “DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION”.

In this file: On Board Diagnosis Logic (EC-324); DTC Confirmation Procedure (EC-324); Wiring Diagram (EC-326).

# [EC-324] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

With the Air/Fuel Mixture Ratio Self-Learning Control, the actual mixture ratio can be brought closely to the theoretical mixture ratio based on the mixture ratio feedback signal from the air fuel ratio (A/F) sensors 1. The ECM calculates the necessary compensation to correct the offset between the actual and the theoretical ratios. In case the amount of the compensation value is extremely large (The actual mixture ratio is too lean.), the ECM judges the condition as the fuel injection system malfunction and lights up the MIL (2 trip detection logic).

| Sensor | Input signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Air fuel ratio (A/F) sensor 1 | Density of oxygen in exhaust gas (Mixture ratio feedback signal) | Fuel injection control | Fuel injector |

# [EC-324] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0171 0171 (Bank 1) | Fuel injection system too lean | • Fuel injection system does not operate properly. • The amount of mixture ratio compensation is too large. (The mixture ratio is too lean.) | • Intake air leaks • Air fuel ratio (A/F) sensor 1 • Fuel injector • Exhaust gas leaks • Incorrect fuel pressure • Lack of fuel • Mass air flow sensor • Incorrect PCV hose connection |
| P0174 0174 (Bank 2) | Fuel injection system too lean | • Fuel injection system does not operate properly. • The amount of mixture ratio compensation is too large. (The mixture ratio is too lean.) | • Intake air leaks • Air fuel ratio (A/F) sensor 1 • Fuel injector • Exhaust gas leaks • Incorrect fuel pressure • Lack of fuel • Mass air flow sensor • Incorrect PCV hose connection |

# [EC-324] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Turn ignition switch ON and select “SELF-LEARNING CONT” in “WORK SUPPORT” mode with CON- SULT-III.
4. Clear the self-learning control coefficient by touching “CLEAR”.
5. Start engine again and le it idle for at least 10 minutes.
6. Check 1st trip DTC. The 1st trip DTC P0171 or P0174 should be detected at this stage, if a malfunction exists. If so, go to EC-330, "Diagnostic Procedure" .
    **NOTE:**
    If 1st trip DTC is not detected during above procedure, performing the following procedure is advised.
a. Turn ignition switch OFF and wait at least 10 seconds.
b. Start engine and select “DATA MONITOR” mode with CONSULT-III.

(NOT THE END: step c and the rest are on [EC-324]. Search for them before giving this procedure.)

# [EC-324] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps up to b come before this, on [EC-324].)

c. Drive the vehicle under the similar conditions to (1st trip) Freeze Frame Data for 10 minutes. Refer to the table below.
    **Hold the accelerator pedal as steady as possible.**
    The similar conditions to (1st trip) Freeze Frame Data means the vehicle operation that the following conditions should be satisfied at the same time.

| Engine speed | Engine speed in the freeze frame data ± 400 rpm |
|---|---|
| Vehicle speed | Vehicle speed in the freeze frame data ± 10 km/h (6 MPH) |
| Engine coolant temperature (T) condition | When the freeze frame data shows lower than 70 °C (158 °F), T should be lower than 70 °C (158 °F). |
| Engine coolant temperature (T) condition | When the freeze frame data shows higher than or equal to 70 °C (158 °F), T should be higher than or equal to 70 °C (158 °F). |

# [EC-325] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

7. If it is difficult to start engine at step 6, the fuel injection system has a malfunction, too.
8. Crank engine while depressing accelerator pedal. If engine starts, go to EC-330, "Diagnostic Procedure" . If engine does not start, check exhaust and intake air leak visually.
**WITH GST**
1. Start engine and warm it up to normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Disconnect mass air flow sensor (bank 1) harness connector.
[Figure PBIB3501E.]
    1. Mass air flow sensor (with intake air 2. Mass air flow sensor (with intake air
        temperature sensor) (bank 1)    temperature sensor) (bank 2)
4. Restart engine and let it idle for at least 5 seconds.
5. Stop engine and reconnect mass air flow sensor (bank 1) harness connector.
6. Select Service $03 with GST. Make sure DTC P0102 is detected.
7. Select Service $04 with GST and erase the DTC P0102.
8. Start engine again and let it idle for at least 10 minutes.

(NOT THE END: step 9 and the rest are on [EC-325]. Search for them before giving this procedure.)

# [EC-325] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › DTC Confirmation Procedure › WITH GST (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 8 come before this, on [EC-325].)

9. Select Service $07 with GST. The 1st trip DTC P0171 or P0174 should be detected at this stage, if a malfunction exists. If so, go to EC-330, "Diagnostic Procedure" .
    **NOTE:**
    If 1st trip DTC is not detected during above procedure, performing the following procedure is advised.
a. Turn ignition switch OFF and wait at least 10 seconds.
b. Start engine and drive the vehicle under the similar conditions to (1st trip) Freeze Frame Data for 10 minutes. Refer to the table below.
    **Hold the accelerator pedal as steady as possible.**
    The similar conditions to (1st trip) Freeze Frame Data means the vehicle operation that the following conditions should be satisfied at the same time.

(NOT THE END: step 10 and the rest are on [EC-325]. Search for them before giving this procedure.)

# [EC-325] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › DTC Confirmation Procedure › WITH GST (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 9 come before this, on [EC-325].)

| Engine speed | Engine speed in the freeze frame data ± 400 rpm |
|---|---|
| Vehicle speed | Vehicle speed in the freeze frame data ± 10 km/h (6 MPH) |
| Engine coolant temperature (T) condition | When the freeze frame data shows lower than 70 °C (158 °F), T should be lower than 70 °C (158 °F). |
| Engine coolant temperature (T) condition | When the freeze frame data shows higher than or equal to 70 °C (158 °F), T should be higher than or equal to 70 °C (158 °F). |

10. If it is difficult to start engine at step 8, the fuel injection system has a malfunction.
11. Crank engine while depressing accelerator pedal. If engine starts, go to EC-330, "Diagnostic Procedure" . If engine does not start, check exhaust and intake air leak visually.

# [EC-326] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1636E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-FUELB1-01; IGNITION SWITCH; ON OR START; IPDM E/R; FUSE BLOCK; (INTELLIGENT; POWER; REFER TO PG-POWER.; 10A; (J/B); 15A; DISTRIBUTION; M4; 85; MODULE ENGINE; 24; ROOM); E7; B/W; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; M72; E12; NAVIGATION SYSTEM AND TELEPHONE; HH; *1; B:NT; P/L; F102; R/W; F3; B/W :; TO EC-AF1HB2; R/L; AIR FUEL; RATIO (A/F); SENSOR 1; (BANK 1); F49; W/R; FUEL; INJECTOR;

# [EC-326] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1636E, text continued: NO.1; NO.3; NO.5; F53; F54; B/P; TO EC-MAIN; G/Y; R/B; W/B; F103; F151; B113; NT; 89; 81; 86; 57; 61; INJ#1; INJ#3; INJ#5; AFH1; AF+1; AF-1; ECM; F110; F152; E17; E43; F111; B102; REFER TO THE FOLLOWING.; 23; 22; 21; 20; 19; 18; 17; 32; 31; 30; 29; 28;
[Wiring diagram TBWT1636E, text continued: 27; 26; 25; GY; H.S.; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; F52; BOX (J/B); 13; 33; 37; 41; 45; 49; 53; 65; 69; 73; 77; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 66; 70; 74; 78; 82; 90; 94; 11; 15; 35; 39; 43; 47;

# [EC-326] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1636E, text continued: 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; BR; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88; 92; 96.]

# [EC-327] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 1 | W/R | A/F sensor 1 heater (bank 1) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8V★ |
| 57 | L | A/F sensor 1 (bank 1) | [Ignition switch: ON] | 2.2V |

# [EC-327] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 61 | R | A/F sensor 1 (bank 1) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |
| 81 | R/B | Fuel injector No. 3 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-327] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 86 | W/B | Fuel injector No. 5 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |
| 89 | G/Y | Fuel injector No. 1 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-327] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 1 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 81 86 89 | R/B W/B G/Y | Fuel injector No. 3 Fuel injector No. 5 Fuel injector No. 1 | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3556E] BATTERY VOLTAGE (11 - 14V)★ |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
[Figure PBIB3555E. Text in the figure: 50mSec/div; 10V/div.]
[Figure PBIB3556E. Text in the figure: 50mSec/div; 10V/div.]

# [EC-328] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1638E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-FUELB2-01; IGNITION SWITCH; ON OR START; IPDM E/R; FUSE BLOCK; (INTELLIGENT; POWER; REFER TO PG-POWER.; 10A; (J/B); 15A; DISTRIBUTION; M4; 85; MODULE ENGINE; 24; ROOM); E7; B/W; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; : WITH VDC SYSTEM,; M72; E12; NAVIGATION SYSTÉM OR TELEPHONE; HH; : WITHOUT VDC SYSTEM,; P/L; F102; R/W; F3; NAVIGATION SYSTEM AND TELEPHONE; *1; B:NT; B/W :; AIR FUEL; RATIO (A/F); SENSOR 1; (BANK 2); F64; GY/L; PU; LG; FUEL; INJECTOR;

# [EC-328] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1638E, text continued: NO.2; NO.4; NO.6; F66; F68; B/P; TO EC-MAIN; BR; Y/R; L/R; F103; F151; B113; NT; 90; 82; 65; 66; INJ#2; INJ#4; INJ#6; AFH2; AF+2; AF-2; ECM; F110; F152; E17; E43; F111; B102; REFER TO THE FOLLOWING.; 23; 22; 21; 20; 19; 18; 17; 32; 31; 30; 29; 28; 27;
[Wiring diagram TBWT1638E, text continued: 26; 25; GY; H.S.; JUNCTION (SMJ); -SUPER MULTIPLE; -FUSE BLOCK-JUNCTION; F67; BOX (J/B); 13; 33; 37; 41; 45; 49; 53; 57; 61; 69; 73; 77; 81; 89; 93; 10; 14; 34; 38; 42; 46; 50; 54; 58; 62; 70; 74; 78; 86; 94; 11; 15; 35; 39; 43; 47;

# [EC-328] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1638E, text continued: 51; 55; 59; 63; 67; 71; 75; 79; 83; 87; 91; 95; 12; 16; 36; 40; 44; 48; 52; 56; 60; 64; 68; 72; 76; 80; 84; 88; 92; 96.]

# [EC-329] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 5 | GY/L | A/F sensor 1 heater (bank 2) | [Engine is running] • Warm-up condition • Idle speed (More than 140 seconds after starting engine) | [Figure PBIB3538E] 2.9 - 8.8★ |
| 65 | PU | A/F sensor 1 (bank 2) | [Ignition switch: ON] | 2.2V |

# [EC-329] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 66 | LG | A/F sensor 1 (bank 2) | [Ignition switch: ON] • Warm-up condition • Engine speed: 2,000 rpm | 1.8V Output voltage varies with air fuel ratio. |
| 82 | L/R | Fuel injector No. 6 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-329] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 85 | BR | Fuel injector No. 2 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |
| 90 | Y/R | Fuel injector No. 4 | [Engine is running] • Warm-up condition • Idle speed NOTE: The pulse cycle changes depending on rpm at idle. | [Figure PBIB3555E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-329] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Wiring Diagram › BANK 2 (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 82 85 90 | L/R BR Y/R | Fuel injector No. 6 Fuel injector No. 2 Fuel injector No. 4 | [Engine is running] • Warm-up condition • Engine speed: 2,000 rpm | [Figure PBIB3556E] BATTERY VOLTAGE (11 - 14V)★ |

[Figure PBIB3538E. Text in the figure: 50mSec/div; 5V/div.]
[Figure PBIB3555E. Text in the figure: 50mSec/div; 10V/div.]
[Figure PBIB3556E. Text in the figure: 50mSec/div; 10V/div.]
