# [EC-543 to EC-555] DTC P1217 ENGINE OVER TEMPERATURE — Description — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-543 to EC-555 (EC.pdf pages 543–555), parts group 00000, Revision: 2006 November. Part 1 of 2 of the topic “DTC P1217 ENGINE OVER TEMPERATURE”.

In this file: Description (EC-543); CONSULT-III Reference Value in Data Monitor Mode (EC-544); On Board Diagnosis Logic (EC-544); Overall Function Check (EC-545); Wiring Diagram (EC-547); Diagnostic Procedure (EC-549).

# [EC-543] DTC P1217 ENGINE OVER TEMPERATURE › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

**NOTE:**
• If DTC P1217 is displayed with DTC U1000 or U1001, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC P1217 is displayed with DTC U1010, first perform the trouble diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION" .

# [EC-543] DTC P1217 ENGINE OVER TEMPERATURE › Description › SYSTEM DESCRIPTION › Cooling Fan Control — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) Camshaft position sensor (PHASE) | Engine speed*¹ | Cooling fan control | IPDM E/R (Cooling fan relays) |
| Battery | Battery voltage*¹ | Cooling fan control | IPDM E/R (Cooling fan relays) |
| Wheel sensor | Vehicle speed*² | Cooling fan control | IPDM E/R (Cooling fan relays) |
| Engine coolant temperature sensor | Engine coolant temperature | Cooling fan control | IPDM E/R (Cooling fan relays) |
| Air conditioner switch | Air conditioner ON signal*² | Cooling fan control | IPDM E/R (Cooling fan relays) |
| Refrigerant pressure sensor | Refrigerant pressure | Cooling fan control | IPDM E/R (Cooling fan relays) |

*1: The ECM determines the start signal status by the signals of engine speed and battery voltage. *2: This signal is sent to ECM through CAN communication line.

# [EC-543] DTC P1217 ENGINE OVER TEMPERATURE › Description › SYSTEM DESCRIPTION › Cooling Fan Control (continued) — 2007 350Z service manual, Engine Control System

The ECM controls the cooling fan corresponding to the vehicle speed, engine coolant temperature, refrigerant pressure, and air conditioner ON signal. The control system has 3-step control [HIGH/LOW/OFF].
**Cooling Fan Operation**
[Figure PBIB2483E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Air conditioner switch is ON.; Refrigerant pressure is less than; Refrigerant pressure is more than; Engine coolant temperature; °℃ (°F); Air conditioner switch is OFF.; C (°F); 1,580 kPa (16.12 kg/cm², 229.1 psi).; 100 (212); 98 (208); (12) (50); Vehicle speed km/h (MPH); : Cooling fans do not operate.; : Cooling fans operate at Low speed.; : Cooling fans operate at High speed..]

# [EC-544] DTC P1217 ENGINE OVER TEMPERATURE › Description › SYSTEM DESCRIPTION › Cooling Fan Relay Operation — 2007 350Z service manual, Engine Control System

The ECM controls cooling fan relays in the IPDM E/R through CAN communication line.

| Cooling fan speed | Cooling fan relay |  |  |
|---|---|---|---|
| Cooling fan speed | 1 | 2 | 3 |
| Stop | OFF | OFF | OFF |
| Low | ON | OFF | OFF |
| High | ON | ON | ON |

**COMPONENT DESCRIPTION**
**Cooling Fan Motor**
The cooling fan operates at each speed when the current flows in the cooling fan motor as follows.

| Cooling fan speed | Cooling fan motor terminals |  |
|---|---|---|
| Cooling fan speed | (+) | (−) |
| Low | 1 | 4 |
| Low | 2 | 3 |
| High | 1 and 2 | 3 and 4 |

# [EC-544] DTC P1217 ENGINE OVER TEMPERATURE › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| AIR COND SIG | • Engine: After warming up, idle the engine | Air conditioner switch: OFF | OFF |
| AIR COND SIG | • Engine: After warming up, idle the engine | Air conditioner switch: ON (Compressor operates.) | ON |
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is 97°C (206°F) or less | OFF |
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is between 98°C (208°F) and 99°C (210°F) | LOW |
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is 100°C (212°F) or more | HI |

# [EC-544] DTC P1217 ENGINE OVER TEMPERATURE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

If the cooling fan or another component in the cooling system malfunctions, engine coolant temperature will rise. When the engine coolant temperature reaches an abnormally high temperature condition, a malfunction is indicated.
**This self-diagnosis has the one trip detection logic.**

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P1217 1217 | Engine over temperature (Overheat) | • Cooling fan does not operate properly (Overheat). • Cooling fan system does not operate properly (Overheat). • Engine coolant was not added to the system using the proper filling method. • Engine coolant is not within the specified range. | • Harness or connectors (The cooling fan circuit is open or shorted.) • Cooling fan • IPDM E/R (Cooling fan relays) • Radiator hose • Radiator • Radiator cap • Water pump • Thermostat For more information, refer to EC-555, "Main 12 Causes of Overheating" . |

# [EC-545] DTC P1217 ENGINE OVER TEMPERATURE › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

**CAUTION:**
**When a malfunction is indicated, be sure to replace the coolant. Refer to CO-10, "Changing Engine Coolant" . Also, replace the engine oil. Refer to LU-7, "Changing Engine Oil" .**
1. Fill radiator with coolant up to specified level with a filling speed of 2 liters per minute. Be sure to use coolant with the proper mixture ratio. Refer to MA-12, "ANTI-FREEZE COOLANT MIXTURE RATIO" .
2. After refilling coolant, run engine to ensure that no water-flow noise is emitted.

# [EC-545] DTC P1217 ENGINE OVER TEMPERATURE › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the cooling fan. During this check, a DTC might not be confirmed.
**WARNING:**
**Never remove the radiator cap when the engine is hot. Serious burns could be caused by high pressure fluid escaping from the radiator. Wrap a thick cloth around cap. Carefully remove the cap by turning it a quarter turn to allow built-up pressure to escape. Then turn the cap all the way off.**

# [EC-545] DTC P1217 ENGINE OVER TEMPERATURE › Overall Function Check › WITH CONSULT-III — 2007 350Z service manual, Engine Control System

1. Check the coolant level in the reservoir tank and radiator.
[Figure SEF621W. Text in the figure: MAX. T; OK; MIN.上.]
    **NOTE:**
    **Allow engine to cool before checking coolant level.**
    If the coolant level in the reservoir tank and/or radiator is below the proper range, skip the following steps and go to EC-549, "Diagnostic Procedure" .
2. Confirm whether customer filled the coolant or not. If customer filled the coolant, skip the following steps and go to EC-549, "Diagnostic Procedure" .
3. Turn ignition switch ON.
4. Perform “COOLING FAN” in “ACTIVE TEST” mode with CON- SULT-III.
5. If the results are NG, go to EC-549, "Diagnostic Procedure" .

# [EC-545] DTC P1217 ENGINE OVER TEMPERATURE › Overall Function Check › WITH GST — 2007 350Z service manual, Engine Control System

1. Check the coolant level in the reservoir tank and radiator.
[Figure SEF621W. Text in the figure: MAX. T; OK; MIN.上.]
    **NOTE:**
    **Allow engine to cool before checking coolant level.**
    If the coolant level in the reservoir tank and/or radiator is below the proper range, skip the following steps and go to EC-549, "Diagnostic Procedure" .
2. Confirm whether customer filled the coolant or not. If customer filled the coolant, skip the following steps and go to EC-549, "Diagnostic Procedure" .
3. Start engine.
    **CAUTION:**
    **Be careful not to overheat engine.**
4. Turn air conditioner switch ON.
5. Turn blower fan switch ON.

(NOT THE END: step 6 and the rest are on [EC-546]. Search for them before giving this procedure.)

# [EC-546] DTC P1217 ENGINE OVER TEMPERATURE › Overall Function Check › WITH GST (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 5 come before this, on [EC-545].)

6. Make sure that cooling fans operates at low speed. If NG, go to EC-549, "Diagnostic Procedure" . If OK, go to the following steps.
[Figure SEC163BA. Text in the figure: Cooling fan; nn; A/C.]
7. Turn ignition switch OFF.
8. Turn air conditioner switch and blower fan switch OFF.
9. Disconnect engine coolant temperature sensor harness connector.
10. Connect 150Ω resistor to engine coolant temperature sensor harness connector.
11. Restart engine and make sure that cooling fans operates at higher speed than low speed.
[Figure MEC475B. Text in the figure: Cooling fan; Engine coolant; temperature sensor; harness connector; DISCONNECT; Ccc.hn; 150Ω resistor.]
    **CAUTION:**
    **Be careful not to overheat engine.**
12. If NG, go to EC-549, "Diagnostic Procedure" .

# [EC-547] DTC P1217 ENGINE OVER TEMPERATURE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1658E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-COOL/F-01; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; : DATA LINE; : WITH VDC SYSTEM, NAVIGATION SYSTEM OR TELEPHONE; : WITHOUT VDC SYSTEM, NAVIGATION SYSTEM AND TELEPHONE; IGNITION SWITCH; BATTERY; ON OR START; IGNITION; 15A; 10A; RELAY; 78; 71; REFER TO; NEXT; IPDM E/R; PG-POWER.; PAGE; (INTELLIGENT POWER; DISTRIBUTION MODULE; ENGINE ROOM); E9; +IG; +B; CPU; GND; (POWER); (SIGNAL); CAN-H; CAN-L; 38; 60; 48; 49; E108; 2G; M15; 7G; E12; F3; F103; F151; B113;

# [EC-547] DTC P1217 ENGINE OVER TEMPERATURE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1658E, text continued: 114; 113; ECM; F152; E43; M71; B102; REFER TO THE FOLLOWING.; 97; 101105; 109; 117; 121; 125; JUNCTION (SMJ); -SUPER MULTIPLE; 98; 102; 106; 110; 118; 122; 126; 99; 103107; 1115; 119; 123; 127; H.S.; 100; 1041081121161; 120; 124; 128; GY; 37; 44; 36; 43; 42; 41; 35; 40; 39;
[Wiring diagram TBWT1658E, text continued: 34; 33; E8; 5251; 6059; 50; 57; 56; 47; 54; 46; 45; 53; 58; 55.]

# [EC-548] DTC P1217 ENGINE OVER TEMPERATURE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1659E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-COOL/F-02; BATTERY; 40A; B/Y; B/R; 16; 15; PRE-; CEDING; TO; REFER; PAGE; PG-; COOLING; IPDM E/R; POWER.; FAN; RELAY-1; RELAY-2; RELAY-3; (INTELLIGENT; POWER; DISTRIBUTION; MODULE; ENGINE; ROOM); MOTOR MOTOR MOTOR; E5; E6; FAN-1; FAN-2; FAN-3; CPU; 13; 10; 12; 14; 11; R/W; Y/R; MOTOR-2; MOTOR-1; E39; F3; F103;
[Wiring diagram TBWT1659E, text continued: : DETECTABLE LINE FOR DTC; F151; : NON-DETECTABLE LINE FOR DTC; B113; : WITH VDC SYSTEM,; NAVIGATION SYSTÉM OR TELEPHONE; : WITHOUT VDC SYSTEM,; F152; NAVIGATION SYSTEM AND TELEPHONE; B102; 1312; H.S.; E38; GY.]

# [EC-549] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 1. INSPECTION START — 2007 350Z service manual, Engine Control System

Do you have CONSULT-III? Yes or No
  Yes    >> GO TO 2.
  No    >> GO TO 4.

# [EC-549] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 2. CHECK COOLING FAN LOW SPEED OPERATION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine and let it idle.
2. Select “COOLING FAN” in “ACTIVE TEST” mode with CONSULT-III and touch “LOW” on the CONSULT- III screen.
3. Make sure that cooling fans-1 and -2 operate at low speed.
OK or NG
  OK    >> GO TO 3.
  NG    >> Check cooling fan low speed control circuit. (Go to EC-551, "PROCEDURE A" .)

# [EC-549] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 3. CHECK COOLING FAN HIGH SPEED OPERATION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Touch “HIGH” on the CONSULT-III screen.
2. Make sure that cooling fans-1 and -2 operate at higher speed than low speed.
OK or NG
  OK    >> GO TO 6.
  NG    >> Check cooling fan high speed control circuit. (Go to EC-554, "PROCEDURE B" .)

# [EC-549] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 4. CHECK COOLING FAN LOW SPEED OPERATION — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Start engine and let it idle.
2. Turn air conditioner switch ON.
3. Turn blower fan switch ON.
4. Make sure that cooling fans-1 and -2 operate at low speed.
[Figure SEC163BA. Text in the figure: Cooling fan; nn; A/C.]
OK or NG
  OK    >> GO TO 5.
  NG    >> Check cooling fan low speed control circuit. (Go to EC-
          551, "PROCEDURE A" .)

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 5. CHECK COOLING FAN HIGH SPEED OPERATION — 2007 350Z service manual, Engine Control System

**Without CONSULT-III**
1. Turn ignition switch OFF.
2. Turn air conditioner switch and blower fan switch OFF.
3. Disconnect engine coolant temperature sensor harness connector.
4. Connect 150Ω resistor to engine coolant temperature sensor harness connector.
5. Restart engine and make sure that cooling fans-1 and -2 operate at higher speed than low speed.
[Figure MEC475B. Text in the figure: Cooling fan; Engine coolant; temperature sensor; harness connector; DISCONNECT; Ccc.hn; 150Ω resistor.]
OK or NG
  OK    >> GO TO 6.
  NG    >> Check cooling fan high speed control circuit. (Go to EC-
          554, "PROCEDURE B" .)

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 6. CHECK COOLING SYSTEM FOR LEAK — 2007 350Z service manual, Engine Control System

Refer to CO-10, "LEAK CHECK" . OK or NG
  OK    >> GO TO 7.
  NG    >> Check the following for leak.
          • Hose
          • Radiator
          • Water pump

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 7. CHECK RADIATOR CAP — 2007 350Z service manual, Engine Control System

Refer to CO-15, "Checking Radiator Cap" . OK or NG
  OK    >> GO TO 8.
  NG    >> Replace radiator cap.

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 8. CHECK THERMOSTAT — 2007 350Z service manual, Engine Control System

Refer to CO-26, "WATER INLET AND THERMOSTAT ASSEMBLY" . OK or NG
  OK    >> GO TO 9.
  NG    >> Replace thermostat

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 9. CHECK ENGINE COOLANT TEMPERATURE SENSOR — 2007 350Z service manual, Engine Control System

Refer to EC-228, "Component Inspection" . OK or NG
  OK    >> GO TO 10.
  NG    >> Replace engine coolant temperature sensor.

# [EC-550] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › 10. CHECK MAIN 12 CAUSES — 2007 350Z service manual, Engine Control System

If the cause cannot be isolated, go to EC-555, "Main 12 Causes of Overheating" .
        **>> INSPECTION END**

# [EC-551] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 1. CHECK POWER SUPPLY CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect IPDM E/R harness connector E6.
3. Check voltage between IPDM E/R terminals 15, 16 and ground with CONSULT-III or tester.
[Figure PBIB1924E. Text in the figure: DISCONNECT; H.S.; 131211.]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-551] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• 40A fusible links
• Harness for open or short between IPDM E/R and battery
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-552] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 3. CHECK COOLING FAN MOTORS CIRCUIT — 2007 350Z service manual, Engine Control System

1. Disconnect cooling fan motor-1 harness connector and cooling fan motor-2 harness connector.
[Figure PBIB3509E.]
  1. Cooling fan motor-1    2. Cooling fan motor-2
      [white arrow]: Vehicle front
2. Disconnect all IPDM E/R harness connectors.
3. Check harness continuity between the following; cooling fan motor-1 terminal 2 and IPDM E/R terminal 11, cooling fan motor-1 terminal 3 and ground, IPDM E/R terminal 38, 60 and ground, Refer to wiring diagram.
        **Continuity should exist.**
4. Check harness continuity between the following; cooling fan motor-2 terminal 2 and IPDM E/R terminal 10, cooling fan motor-2 terminal 3 and ground. Refer to wiring diagram.
        **Continuity should exist.**
5. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 4.

# [EC-552] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connector E12, F3
• Harness connectors F103, B113 (Models with VDC system, navigation system or telephone) or F151 (Models wiithout VDC system, navigation system and telephone)
• Harness for open or short between cooling fan motors-1, 2 and IPDM E/R
• Harness for open or short between cooling fan motors-1, 2 and ground
• Harness for open or short between IPDM E/R and ground
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-552] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 5. CHECK COOLING FAN MOTORS — 2007 350Z service manual, Engine Control System

Refer to EC-556, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace malfunctioning cooling fan motors.

# [EC-553] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE A › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Perform EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-16, "IPDM E/R (INTELLIGENT POWER DISTRIBUTION MOD-
          ULE ENGINE ROOM)" .
  NG    >> Repair or replace harness or connector.

# [EC-554] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE B › 1. CHECK COOLING FAN MOTORS CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect cooling fan motor-1 harness connector and cooling fan motor-2 harness connector.
[Figure PBIB3509E.]
  1. Cooling fan motor-1    2. Cooling fan motor-2
      [white arrow]: Vehicle front
3. Disconnect all IPDM E/R harness connectors.
4. Check harness continuity between the following; cooling fan motor-1 terminal 1 and IPDM E/R terminal 8, cooling fan motor-1 terminal 4 and IPDM E/R terminal 9, IPDM E/R terminal 14 and ground, Refer to wiring diagram.
        **Continuity should exist.**
5. Also check harness connector for short to ground or short to power.
6. Check harness continuity between the following; cooling fan motor-2 terminal 1 and IPDM E/R terminal 13, cooling fan motor-2 terminal 4 and IPDM E/R terminal 12, Refer to wiring diagram.
        **Continuity should exist.**
7. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-554] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE B › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness for open or short between cooling fan motors-1, 2 and IPDM E/R
• Harness for open or short between IPDM E/R and ground
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-554] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE B › 3. CHECK COOLING FAN MOTORS — 2007 350Z service manual, Engine Control System

Refer to EC-556, "Component Inspection" . OK or NG
  OK    >> GO TO 4.
  NG    >> Replace malfunctioning cooling fan motors.

# [EC-555] DTC P1217 ENGINE OVER TEMPERATURE › Diagnostic Procedure › PROCEDURE B › 4. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Perform EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R. Refer to PG-16, "IPDM E/R (INTELLIGENT POWER DISTRIBUTION MOD-
          ULE ENGINE ROOM)" .
  NG    >> Repair or replace harness or connectors.
