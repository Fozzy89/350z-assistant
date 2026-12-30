# [EC-431 to EC-436] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-431 to EC-436 (EC.pdf pages 431–436), Revision: 2006 November. Part 1 of 2 of the topic “DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE”.

In this file: DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID (EC-431); Description (EC-431); CONSULT-III Reference Value in Data Monitor Mode (EC-431); On Board Diagnosis Logic (EC-432); DTC Confirmation Procedure (EC-432); Wiring Diagram (EC-433); Diagnostic Procedure (EC-435); Component Inspection (EC-436).

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID — 2007 350Z service manual, Engine Control System

VALVE    PFP:14920

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) Camshaft position sensor (PHASE) | Engine speed*¹ | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Mass air flow sensor | Amount of intake air | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Engine coolant temperature sensor | Engine coolant temperature | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Battery | Battery voltage*¹ | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Throttle position sensor | Throttle position | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Accelerator pedal position sensor | Accelerator pedal position | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Air fuel ratio (A/F) sensor 1 | Density of oxygen in exhaust gas (Mixture ratio feedback signal) | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Fuel tank temperature sensor | Fuel temperature in fuel tank | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |
| Wheel sensor | Vehicle speed*² | EVAP canister purge flow control | EVAP canister purge volume control solenoid valve |

*1: ECM determines the start signal status by the signals of engine speed and battery voltage. *2: This signal is sent to the ECM through CAN communication line.

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

This system controls flow rate of fuel vapor from the EVAP canister. The opening of the vapor by-pass passage in the EVAP canister purge volume control solenoid valve changes to control the flow rate. The EVAP canister purge volume control solenoid valve repeats ON/OFF operation according to the signal sent from the ECM. The opening of the valve varies for optimum engine control. The optimum value stored in the ECM is determined by considering various engine conditions. When the engine is operating, the flow rate of fuel vapor from the EVAP canister is regulated as the air flow changes.

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Description › COMPONENT DESCRIPTION — 2007 350Z service manual, Engine Control System

The EVAP canister purge volume control solenoid valve uses a ON/ OFF duty to control the flow rate of fuel vapor from the EVAP canister. The EVAP canister purge volume control solenoid valve is moved by ON/OFF pulses from the ECM. The longer the ON pulse, the greater the amount of fuel vapor that will flow through the valve.
[Figure PBIB3568E.]

# [EC-431] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle (Accelerator pedal is not depressed even slightly, after engine starting) | 0% |
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | — |

# [EC-432] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0444 0444 | EVAP canister purge volume control solenoid valve circuit open | An excessively low voltage signal is sent to ECM through the valve | • Harness or connectors (The solenoid valve circuit is open or shorted.) • EVAP canister purge volume control solenoid valve |
| P0445 0445 | EVAP canister purge volume control solenoid valve circuit shorted | An excessively high voltage signal is sent to ECM through the valve | • Harness or connectors (The solenoid valve circuit is shorted.) • EVAP canister purge volume control solenoid valve |

# [EC-432] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**TESTING CONDITION: Before performing the following procedure, confirm battery voltage is more than 11V at idle.**
**WITH CONSULT-III**
1. Start engine and let it idle for at least 13 seconds.
2. Check 1st trip DTC.
3. If 1st trip DTC is detected, go to EC-435, "Diagnostic Procedure" .

# [EC-432] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › DTC Confirmation Procedure › WITH GST — 2007 350Z service manual, Engine Control System

Follow the procedure “WITH CONSULT-III” above.

# [EC-433] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1648E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-PGC/V-01; 1: DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; BATTERY; 15A; 77; IPDM E/R; (INTELLIGENT; POWER DISTRIBUTION; REFER TO PG-POWER.; MODULE ENGINE; ROOM); ECM; RELAY; E7; E9; 46; 18; BR/Y; E10; E108; 80G; F1; M15; IR; 4H; M72; F102; PURGE VOLUME; EVAP CANISTER; CONTROL; SOLENOID VALVE; F5; GY/R; 24; 125; SSOFF; VBR; EVAP; M71; F110; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 23;

# [EC-433] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1648E, text continued: 22; 21; 20; 19; 17; 52; 51; 50; 49; 48; 47; 45; 32; 31; 30; 29; 28; 27; 26; 25; GY; 60; 59; 58; 57; 56; 55; 54; 53; H.S.; 13; 33; 37; 41; 109; 113; 117; 121; 10; 14; 34; 38; 42; 98; 102;
[Wiring diagram TBWT1648E, text continued: 106; 110; 114; 118; 122; 126; 11; 12; 16; 15; 35; 36; 39; 40; 44; 43; 99; 100104; 103; 108112116120; 107; 11115; 119; 124; 123; 127; 128.]

# [EC-434] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground. Pulse signal is measured by CONSULT-III.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 21 | GY/R | EVAP canister purge volume control solenoid valve | [Engine is running] • Idle speed • Accelerator pedal: Not depressed even slightly, after engine starting. | [Figure PBIB3547E] BATTERY VOLTAGE (11 - 14V)★ |
| 21 | GY/R | EVAP canister purge volume control solenoid valve | [Engine is running] • Engine speed: About 2,000 rpm (More than 100 seconds after starting engine) | [Figure PBIB3548E] BATTERY VOLTAGE (11 - 14V)★ |

# [EC-434] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 24 | BR/Y | ECM relay (Self shut-off) | [Engine is running] [Ignition switch: OFF] • For a few seconds after turning ignition switch OFF | 0 - 1.5V |
| 24 | BR/Y | ECM relay (Self shut-off) | [Ignition switch: OFF] • More than a few seconds after turning ignition switch OFF | BATTERY VOLTAGE (11 - 14V) |
| 125 | R | Power supply for ECM | [Ignition switch: ON] | BATTERY VOLTAGE (11 - 14V) |

[Figure PBIB3547E. Text in the figure: 50mSec/div; 10V/div.]
[Figure PBIB3548E. Text in the figure: 50mSec/div; y my y y; 10V/div.]
  ★: Average voltage for pulse signal (Actual pulse signal can be confirmed by oscilloscope.)

# [EC-435] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 1. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE POWER SUPPLY CIR- — 2007 350Z service manual, Engine Control System

**CUIT**
1. Turn ignition switch OFF.
2. Disconnect EVAP canister purge volume control solenoid valve (2) harness connector.
[Figure PBIB3507E. Text in the figure: LLLLL; LLLL; FF.]
        1 : EVAP service port
3. Turn ignition switch ON.
4. Check voltage between EVAP canister purge volume control solenoid valve terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0148E. Text in the figure: DISCONNECT; T.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 2.

# [EC-435] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 2. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E108, M15
• Harness connectors M72, F102
• Harness for open or short between EVAP canister purge volume control solenoid valve and IPDM E/R
• Harness for open or short between EVAP canister purge volume control solenoid valve and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-435] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 3. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE OUTPUT SIGNAL CIR- CUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Check harness continuity between ECM terminal 21 and EVAP canister purge volume control solenoid valve terminal 2. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK (With CONSULT-III)>>GO TO 4. OK (Without CONSULT-III)>>GO TO 5.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-436] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 4. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE OPERATION — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Reconnect all harness connectors disconnected.
2. Start engine.
3. Perform “PURG VOL CONT/V” in “ACTIVE TEST” mode with CONSULT-III. Check that engine speed varies according to the valve opening.
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-436] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 5. CHECK EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE — 2007 350Z service manual, Engine Control System

Refer to EC-436, "Component Inspection" . OK or NG
  OK    >> GO TO 6.
  NG    >> Replace EVAP canister purge volume control solenoid valve.

# [EC-436] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Diagnostic Procedure › 6. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**

# [EC-436] DTC P0444, P0445 EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › Component Inspection › EVAP CANISTER PURGE VOLUME CONTROL SOLENOID VALVE › With CONSULT-III — 2007 350Z service manual, Engine Control System

Check air passage continuity of EVAP canister purge volume control solenoid valve under the following conditions.
[Figure PBIB3567E.]

| Condition (PURG VOL CONT/V value) | Air passage continuity between A and B |
|---|---|
| 100% | Yes |
| 0% | No |

**Without CONSULT-III**
Check air passage continuity of EVAP canister purge volume control solenoid valve under the following conditions.
[Figure PBIB3571E. Text in the figure: FUSE; BAT.]

| Condition | Air passage continuity between A and B |
|---|---|
| 12V direct current supply between terminals 1 and 2 | Yes |
| No supply | No |
