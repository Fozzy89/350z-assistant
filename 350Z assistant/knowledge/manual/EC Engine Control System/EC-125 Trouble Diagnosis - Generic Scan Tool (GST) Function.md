# [EC-125 to EC-131] TROUBLE DIAGNOSIS — Generic Scan Tool (GST) Function — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-125 to EC-131 (EC.pdf pages 125–131), parts group 00004, Revision: 2006 November. Part 7 of 7 of the topic “TROUBLE DIAGNOSIS”.

In this file: Generic Scan Tool (GST) Function (EC-125); CONSULT-III Reference Value in Data Monitor (EC-127).

# [EC-125] TROUBLE DIAGNOSIS › CONSULT-III Function (ENGINE) › SRT STATUS Mode — 2007 350Z service manual, Engine Control System

For details, refer to EC-53, "SYSTEM READINESS TEST (SRT) CODE" .
**SRT WORK SUPPORT Mode**
This mode enables a technician to drive a vehicle to set the SRT while monitoring the SRT status.
**DTC WORK SUPPORT Mode**

| Test mode | Test item | Corresponding DTC No. | Reference page |
|---|---|---|---|
| EVAPORATIVE SYS- TEM | PURG FLOW P0441 | P0441 | EC-411 |
| EVAPORATIVE SYS- TEM | EVP SML LEAK P0442/P1442* | P0442 | EC-416 |
| EVAPORATIVE SYS- TEM | EVP V/S LEAK P0456/P1456* | P0456 | EC-482 |
| EVAPORATIVE SYS- TEM | PURG VOL CN/V P1444 | P0443 | EC-423 |
| A/F SEN1 | A/F SEN1 (B1) P1276 | P0130 | EC-248 |
| A/F SEN1 | A/F SEN1 (B1) P1278/P1279 | P0133 | EC-275 |

# [EC-125] TROUBLE DIAGNOSIS › CONSULT-III Function (ENGINE) › DTC WORK SUPPORT Mode (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Test mode | Test item | Corresponding DTC No. | Reference page |
|---|---|---|---|
| A/F SEN1 | A/F SEN1 (B2) P1286 | P0150 | EC-248 |
| A/F SEN1 | A/F SEN1 (B2) P1288/P1289 | P0153 | EC-275 |
| HO2S2 | HO2S2 (B1) P0139 | P0139 | EC-313 |
| HO2S2 | HO2S2 (B1) P1146 | P0138 | EC-298 |
| HO2S2 | HO2S2 (B1) P1147 | P0137 | EC-287 |
| HO2S2 | HO2S2 (B2) P0159 | P0159 | EC-313 |

# [EC-125] TROUBLE DIAGNOSIS › CONSULT-III Function (ENGINE) › DTC WORK SUPPORT Mode (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Test mode | Test item | Corresponding DTC No. | Reference page |
|---|---|---|---|
| HO2S2 | HO2S2 (B2) P1166 | P0158 | EC-298 |
| HO2S2 | HO2S2 (B2) P1167 | P0157 | EC-287 |

*: DTC P1442 and P1456 does not apply to Z33 models but appears in DTC WORK SUPPORT Mode screens.

# [EC-125] TROUBLE DIAGNOSIS › Generic Scan Tool (GST) Function › DESCRIPTION — 2007 350Z service manual, Engine Control System

Generic Scan Tool (OBDII scan tool) complying with SAE J1978 has 8 different functions explained below. ISO9141 is used as the protocol. The name GST or Generic Scan Tool is used in this service manual.
[Figure SEF139P. Text in the figure: Generic Scan Tool (GST): Sample.]
**FUNCTION**

| Diagnostic test mode |  | Function |
|---|---|---|
| Service $01 | READINESS TESTS | This diagnostic service gains access to current emission-related data values, including analog inputs and outputs, digital inputs and outputs, and system status information. |
| Service $02 | (FREEZE DATA) | This diagnostic service gains access to emission-related data value which were stored by ECM during the freeze frame. For details, refer to EC-53, "FREEZE FRAME DATA AND 1ST TRIP FREEZE FRAME DATA" . |
| Service $03 | DTCs | This diagnostic service gains access to emission-related power train trouble codes which were stored by ECM. |

# [EC-126] TROUBLE DIAGNOSIS › Generic Scan Tool (GST) Function › FUNCTION (continued) — 2007 350Z service manual, Engine Control System

| Diagnostic test mode |  | Function |
|---|---|---|
| Service $04 | CLEAR DIAG INFO | This diagnostic service can clear all emission-related diagnostic information. This includes: • Clear number of diagnostic trouble codes (Service $01) • Clear diagnostic trouble codes (Service $03) • Clear trouble code for freeze frame data (Service $01) • Clear freeze frame data (Service $02) • Reset status of system monitoring test (Service $01) • Clear on board monitoring test results (Service $06 and $07) |
| Service $06 | (ON BOARD TESTS) | This diagnostic service accesses the results of on board diagnostic monitoring tests of specific components/systems that are not continuously monitored. |
| Service $07 | (ON BOARD TESTS) | This diagnostic service enables the off board test drive to obtain test results for emission-related powertrain components/systems that are continuously monitored during normal driving conditions. |

# [EC-126] TROUBLE DIAGNOSIS › Generic Scan Tool (GST) Function › FUNCTION (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Diagnostic test mode |  | Function |
|---|---|---|
| Service $08 | — | This diagnostic service can close EVAP system in ignition switch ON position (Engine stopped). When this diagnostic service is performed, EVAP canister vent control valve can be closed. In the following conditions, this mode cannot function. • Low ambient temperature • Low battery voltage • Engine running • Ignition switch OFF • Low fuel temperature • Too much pressure is applied to EVAP system |
| Service $09 | (CALIBRATION ID) | This diagnostic service enables the off-board test device to request specific vehicle information such as Vehicle Identification Number (VIN) and Calibration IDs. |

# [EC-126] TROUBLE DIAGNOSIS › Generic Scan Tool (GST) Function › INSPECTION PROCEDURE — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Connect GST to data link connector (1), which is located under LH dash panel near the hood opener handle.
[Figure PBIB3500E.]
        2 : Hood opener handle
3. Turn ignition switch ON.
[Figure SEF398S. Text in the figure: VTX GENERIC OBD II; PROGRAM CARD; Press [ENTER]; Sample screen*.]
4. Enter the program according to instruction on the screen or in the operation manual. (*: Regarding GST screens in this section, sample screens are shown.)

(NOT THE END: step 5 and the rest are on [EC-127]. Search for them before giving this procedure.)

# [EC-127] TROUBLE DIAGNOSIS › Generic Scan Tool (GST) Function › INSPECTION PROCEDURE (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 4 come before this, on [EC-126].)

5. Perform each diagnostic mode according to each service procedure.
[Figure SEF416S. Text in the figure: OBD II FUNCTIONS; FO: DATA LIST; F1: FREEZE DATA; F2: DTCS; F3: SNAPSHOT; F4: CLEAR DIAG INFO; F5: O2 TEST RESULTS; F6: READINESS TESTS; F7: ON BOARD TESTS; F8: EXPAND DIAG PROT; F9: UNIT CONVERSION; Sample screen*.]
    **For further information, see the GST Operation Manual of the tool maker.**

# [EC-127] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor — 2007 350Z service manual, Engine Control System

Remarks:
• Specification data are reference values.
• Specification data are output/input values which are detected or supplied by the ECM at the connector. * Specification data may not be directly related to their components signals/values/operations. i.e. Adjust ignition timing with a timing light before monitoring IGN TIMING, because the monitor may show the specification data in
spite of the ignition timing not being adjusted to the specification data. This IGN TIMING monitors the data calculated by the ECM according to the signals input from the camshaft position sensor and other ignition timing related sensors.

# [EC-127] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| ENG SPEED | • Run engine and compare CONSULT-III value with the tachometer indication. |  | Almost the same speed as the tachometer indication |
| MAS A/F SE-B1 | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . |
| MAS A/F SE-B2 | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . |
| B/FUEL SCHDL | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . |

# [EC-127] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| A/F ALPHA-B1 A/F ALPHA-B2 | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . | See EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . |
| COOLAN TEMP/S | • Engine: After warming up |  | More than 70°C (158°F) |
| A/F SEN1 (B1) A/F SEN1 (B2) | • Engine: After warming up | Maintaining engine speed at 2,000 rpm | Fluctuates around 2.2V |
| HO2S2 (B1) HO2S2 (B2) | • Revving engine from idle to 3,000 rpm quickly after the following conditions are met – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load |  | 0 - 0.3V ←→ Approx. 0.6 - 1.0V |

# [EC-127] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| HO2S2 MNTR(B1) HO2S2 MNTR(B2) | • Revving engine from idle to 3,000 rpm quickly after the following conditions are met – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load |  | LEAN ←→ RICH |
| VHCL SPEED SE | • Turn drive wheels and compare CONSULT-III value with the speedometer indication. |  | Almost the same speed as the speedometer indication |
| BATTERY VOLT | • Ignition switch: ON (Engine stopped) |  | 11 - 14V |
| ACCEL SEN 1 | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | 0.5 - 1.0V |
| ACCEL SEN 1 | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully depressed | 4.0 - 4.8V |

# [EC-127] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| ACCEL SEN 2*¹ | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | 0.3 - 1.2V |
| ACCEL SEN 2*¹ | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully depressed | 3.9 - 4.8V |
| TP SEN 1-B1 TP SEN 2-B1*¹ | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T) or 1st (M/T) position | Accelerator pedal: Fully released | More than 0.36V |
| TP SEN 1-B1 TP SEN 2-B1*¹ | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T) or 1st (M/T) position | Accelerator pedal: Fully depressed | Less than 4.75V |
| FUEL T/TMP SE | • Ignition switch: ON |  | Indicates fuel tank temperature |

Indicates intake air tempera-
INT/A TEMP SE    • Ignition switch: ON    ture

# [EC-128] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EVAP SYS PRES | • Ignition switch: ON |  | Approx. 1.8 - 4.8V |
| FUEL LEVEL SE | • Ignition switch: ON |  | Depending on fuel level of fuel tank |
| START SIGNAL | • Ignition switch: ON → START → ON |  | OFF → ON → OFF |
| CLSD THL POS | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Fully released | ON |
| CLSD THL POS | • Ignition switch: ON (Engine stopped) | Accelerator pedal: Slightly depressed | OFF |
| AIR COND SIG | • Engine: After warming up, idle the engine | Air conditioner switch: OFF | OFF |
| AIR COND SIG | • Engine: After warming up, idle the engine | Air conditioner switch: ON (Compressor operates.) | ON |
| P/N POSI SW | • Ignition switch: ON | Shift lever: P or N (A/T), Neutral (M/T) position | ON |

# [EC-128] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| P/N POSI SW | • Ignition switch: ON | Shift lever: Except above position | OFF |
| PW/ST SIGNAL | • Engine: After warming up, idle the engine | Steering wheel: Not being turned | OFF |
| PW/ST SIGNAL | • Engine: After warming up, idle the engine | Steering wheel: Being turned | ON |
| LOAD SIGNAL | • Ignition switch: ON | Rear window defogger switch: ON and/ or lighting switch: 2nd position | ON |
| LOAD SIGNAL | • Ignition switch: ON | Rear window defogger switch and lighting switch: OFF | OFF |
| IGNITION SW | • Ignition switch: ON → OFF → ON |  | ON → OFF → ON |
| HEATER FAN SW | • Engine: After warming up, idle the engine | Heater fan switch: ON | ON |
| HEATER FAN SW | • Engine: After warming up, idle the engine | Heater fan switch: OFF | OFF |

# [EC-128] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| BRAKE SW | • Ignition switch: ON | Brake pedal: Fully released | OFF |
| BRAKE SW | • Ignition switch: ON | Brake pedal: Slightly depressed | ON |
| INJ PULSE-B1 INJ PULSE-B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 2.0 - 3.0 msec |
| INJ PULSE-B1 INJ PULSE-B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | 1.9 - 2.9 msec |
| IGN TIMING | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 6° - 16° BTDC |

# [EC-128] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| IGN TIMING | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | 25° - 45° BTDC |
| CAL/LD VALUE | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 5% - 35% |
| CAL/LD VALUE | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,500 rpm | 5% - 35% |
| MASS AIRFLOW | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 2.0 - 6.0 g·m/s |

# [EC-128] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| MASS AIRFLOW | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,500 rpm | 7.0 - 20.0 g·m/s |
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle (Accelerator pedal is not depressed even slightly, after engine starting) | 0% |
| PURG VOL C/V | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | — |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| INT/V TIM(B1) INT/V TIM(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | −5° - 5°CA |
| INT/V TIM(B1) INT/V TIM(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | Approx. 0° - 30°CA |
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | −5° - 5°CA |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EXH/V TIM B1 EXH/V TIM B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0° - 30°CA |
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 0% - 2% |
| INT/V SOL(B1) INT/V SOL(B2) | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | 2,000 rpm | Approx. 0% - 50% |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Idle | 0% - 2% |
| EX VTC DTY B1 EX VTC DTY B2 | • Engine: After warming up • Shift lever: P or N (A/T), Neutral (M/T) position • Air conditioner switch: OFF • No load | Around 2,500 rpm while the engine speed is rising | Approx. 0% - 70% |
| TP SEN 1-B2 TP SEN 2-B2*¹ | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T) or 1st (M/T) position | Accelerator pedal: Fully released | More than 0.36V |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| TP SEN 1-B2 TP SEN 2-B2*¹ | • Ignition switch: ON (Engine stopped) • Shift lever: D (A/T) or 1st (M/T) position | Accelerator pedal: Fully depressed | Less than 4.75V |
| AIR COND RLY | • Engine: After warming up, idle the engine | Air conditioner switch: OFF | OFF |
| AIR COND RLY | • Engine: After warming up, idle the engine | Air conditioner switch: ON (Compressor operates) | ON |
| FUEL PUMP RLY | • For 1 second after turning ignition switch ON • Engine running or cranking |  | ON |
| FUEL PUMP RLY | • Except above conditions |  | OFF |
| VENT CONT/V | • Ignition switch: ON |  | OFF |
| THRTL RELAY | • Ignition switch: ON |  | ON |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is 97°C (206°F) or less | OFF |
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is between 98°C (208°F) and 99°C (210°F) | LOW |
| COOLING FAN | • Engine: After warming up, idle the engine • Air conditioner switch: OFF | Engine coolant temperature is 100°C (212°F) or more | HI |
| HO2S2 HTR (B1) HO2S2 HTR (B2) | • Engine speed: Below 3,600 rpm after the following conditions are met. – Engine: After warming up – Keeping the engine speed between 3,500 and 4,000 rpm for 1 minute and at idle for 1 minute under no load |  | ON |

# [EC-129] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| HO2S2 HTR (B1) HO2S2 HTR (B2) | • Engine speed: Above 3,600 rpm | • Engine speed: Above 3,600 rpm | OFF |
| I/P PULLY SPD | • Vehicle speed: More than 20 km/h (12 MPH) | • Vehicle speed: More than 20 km/h (12 MPH) | Almost the same speed as the tachometer indication |
| VEHICLE SPEED | • Turn drive wheels and compare CONSULT-III value with the speedometer indication. |  | Almost the same speed as the speedometer indication |

# [EC-130] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| IDL A/V LEARN | • Engine: Running | Idle air volume learning has not been performed yet. | YET |
| IDL A/V LEARN | • Engine: Running | Idle air volume learning has already been performed successfully. | CMPLT |
| ENG OIL TEMP | • Engine: After warming up |  | More than 70°C (158°F) |
| TRVL AFTER MIL | • Ignition switch: ON | Vehicle has traveled after MIL has turned ON. | 0 - 65,535 km (0 - 40,723 mile) |
| A/F S1 HTR(B1) A/F S1 HTR(B2) | • Engine: After warming up, idle the engine (More than 140 seconds after starting engine) |  | 4 - 100% |
| AC PRESS SEN | • Engine: Idle • Both A/C switch and blower switch are ON. (Compressor operates.) |  | 1.0 - 4.0V |

# [EC-130] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| VHCL SPEED SE | • Turn drive wheels and compare CONSULT-III value with the speedometer indication. |  | Almost the same speed as the speedometer indication |
| SET VHCL SPD | • Engine: Running | ASCD: Operating | The preset vehicle speed is displayed. |
| MAIN SW | • Ignition switch: ON | MAIN switch: Pressed | ON |
| MAIN SW | • Ignition switch: ON | MAIN switch: Released | OFF |
| CANCEL SW | • Ignition switch: ON | CANCEL switch: Pressed | ON |
| CANCEL SW | • Ignition switch: ON | CANCEL switch: Released | OFF |
| RESUME/ACC SW | • Ignition switch: ON | RESUME/ACCELERATE switch: Pressed | ON |
| RESUME/ACC SW | • Ignition switch: ON | RESUME/ACCELERATE switch: Released | OFF |
| SET SW | • Ignition switch: ON | SET/COAST switch: Pressed | ON |

# [EC-130] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| SET SW | • Ignition switch: ON | SET/COAST switch: Released | OFF |
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Fully released (A/T) • Brake pedal and clutch pedal: Fully released (M/T) | ON |
| BRAKE SW1 (ASCD brake switch) | • Ignition switch: ON | • Brake pedal: Slightly depressed (A/T) • Brake pedal and/or clutch pedal: Slightly depressed (M/T) | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Fully released | OFF |
| BRAKE SW2 (Stop lamp switch) | • Ignition switch: ON | Brake pedal: Slightly depressed | ON |
| VHCL SPD CUT | • Ignition switch: ON |  | NON |
| LO SPEED CUT | • Ignition switch: ON |  | NON |
| AT OD MONITOR | • Ignition switch: ON |  | OFF |
| AT OD CANSEL | • Ignition switch: ON |  | OFF |

# [EC-130] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| CRUISE LAMP | • Ignition switch: ON | MAIN switch: Pressed at the 1st time → at the 2nd time | ON → OFF |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89MPH) | ASCD: Operating | ON |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89MPH) | ASCD: Not operating | OFF |
| EXH V/T LEARN | • Engine: Running | Exhaust Valve Timing Control Learning has not been performed yet. | YET |
| EXH V/T LEARN | • Engine: Running | Exhaust Valve Timing Control Learning has not been performed yet. | CMPLT |
| A/F ADJ B1 | • Engine: Running |  | –0.330 - 0.330 |

A/F ADJ B2    • Engine: Running    –0.330 - 0.330

# [EC-131] TROUBLE DIAGNOSIS › CONSULT-III Reference Value in Data Monitor (continued) — 2007 350Z service manual, Engine Control System

*1: Accelerator pedal position sensor 2 signal and throttle position sensor 2 signal are converted by ECM internally. Thus, they differ from ECM terminals voltage signal.
