# [EC-87 to EC-92] TROUBLE DIAGNOSIS — DTC Inspection Priority Chart — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-87 to EC-92 (EC.pdf pages 87–92), parts group 00004, Revision: 2006 November. Part 2 of 7 of the topic “TROUBLE DIAGNOSIS”.

In this file: DTC Inspection Priority Chart (EC-87); Fail-safe Chart (EC-89); Symptom Matrix Chart (EC-90).

# [EC-87] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart — 2007 350Z service manual, Engine Control System

If some DTCs are displayed at the same time, perform inspections one by one based on the following priority chart.
**NOTE:**
• If DTC U1000 or U1001 is displayed with other DTC, first perform the trouble diagnosis for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN COMMUNICATION LINE" .
• If DTC U1010 is displayed with other DTC, first perform the diagnosis for DTC U1010. Refer to EC-154, "DTC U1010 CAN COMMUNICATION".

# [EC-87] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart (continued) — 2007 350Z service manual, Engine Control System

| Priority | Detected items (DTC) |
|---|---|
| 1 | • U1000 U1001 CAN communication line • U1010 CAN communication • P0101 P0102 P0103 P010B P010C P010D Mass air flow sensor • P0112 P0113 P0127 Intake air temperature sensor • P0117 P0118 P0125 Engine coolant temperature sensor • P0122 P0123 P0222 P0223 P0227 P0228 P1225 P1226 P1234 P1235 P1239 P2132 P2133 P2135 Throttle position sensor • P0128 Thermostat function • P0181 P0182 P0183 Fuel tank temperature sensor • P0196 P0197 P0198 Engine oil temperature sensor • P0327 P0328 P0332 P0333 Knock sensor • P0335 Crankshaft position sensor (POS) • P0340 P0345 Camshaft position sensor (PHASE) • P0460 P0461 P0462 P0463 Fuel level sensor • P0500 Vehicle speed sensor • P0605 ECM • P0643 Sensor power supply • |

# [EC-87] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Priority | Detected items (DTC) |
|---|---|
| 1 | P0700 TCM • P0705 P0850 Park/neutral position (PNP) switch • P1610 - P1615 NATS • P2122 P2123 P2127 P2128 P2138 Accelerator pedal position sensor |

# [EC-88] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart (continued) — 2007 350Z service manual, Engine Control System

| Priority | Detected items (DTC) |
|---|---|
| 2 | • P0031 P0032 P0051 P0052 Air fuel ratio (A/F) sensor 1 heater • P0037 P0038 P0057 P0058 Heated oxygen sensor 2 heater • P0075 P0081 Intake valve timing control solenoid valve • P0078 P0084 Exhaust valve timing control magnet retarder* • P0130 P0131 P0132 P0133 P0150 P0151 P0152 P0153 P2A00 P2A03 Air fuel ratio (A/F) sensor 1 • P0137 P0138 P0139 P0158 P0159 Heated oxygen sensor 2 • P0441 EVAP control system purge flow monitoring • P0443 P0444 P0445 EVAP canister purge volume control solenoid valve • P0447 P0448 EVAP canister vent control valve • P0451 P0452 P0453 EVAP control system pressure sensor • P0550 Power steering pressure sensor • P0603 ECM power supply • P0710 P0717 P0720 P0731 P0732 P0733 P0734 P0735 |

# [EC-88] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Priority | Detected items (DTC) |
|---|---|
| 2 | P0740 P0744 P0745 P1730 P1752 P1757 P1762 P1767 P1772 P1774 A/T related sensors, solenoid valves and switches • P1078 P1084 Exhaust valve timing control position sensor • P1217 Engine over temperature (OVERHEAT) • P1233 P2101 Electric throttle control function • P1236 P2118 Throttle control motor • P1290 P2103 P2103 Throttle control motor relay • P1805 Brake switch |

# [EC-88] TROUBLE DIAGNOSIS › DTC Inspection Priority Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Priority | Detected items (DTC) |
|---|---|
| 3 | • P0011 P0021 Intake valve timing control • P0014 P0024 Exhaust valve timing control* • P0171 P0172 P0174 P0175 Fuel injection system function • P0300 - P0306 Misfire • P0420 P0430 Three way catalyst function • P0442 EVAP control system (SMALL LEAK) • P0455 EVAP control system (GROSS LEAK) • P0456 EVAP control system (VERY SMALL LEAK) • P0506 P0507 Idle speed control system • P1148 P1168 Closed loop control • P1211 TCS control unit • P1212 TCS communication line • P1238 P2119 Electric throttle control actuator • P1421 Cold start control • P1564 ASCD steering switch • P1572 ASCD brake switch • P1574 ASCD vehicle speed sensor • P1715 Turbine revolution sensor |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart — 2007 350Z service manual, Engine Control System

When the DTC listed below is detected, the ECM enters fail-safe mode and the MIL lights up.

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P0102 P0103 P010C P010D | Mass air flow sensor circuit | Engine speed will not rise more than 2,400 rpm due to the fuel cut. |  |
| P0117 P0118 | Engine coolant temperature sensor circuit | Engine coolant temperature will be determined by ECM based on the time after turning ignition switch ON or START. CONSULT-III displays the engine coolant temperature decided by ECM. |  |
| P0117 P0118 | Engine coolant temperature sensor circuit | Condition | Engine coolant temperature decided (CONSULT-III display) |
| P0117 P0118 | Engine coolant temperature sensor circuit | Just as ignition switch is turned ON or START | 40°C (104°F) |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P0117 P0118 | Engine coolant temperature sensor circuit | More than approx. 4 minutes after ignition ON or START | 80°C (176°F) |
| P0117 P0118 | Engine coolant temperature sensor circuit | Except as shown above | 40 - 80°C (104 - 176°F) (Depends on the time) |
| P0117 P0118 | Engine coolant temperature sensor circuit | When the fail-safe system for engine coolant temperature sensor is activated, the cooling fan operates while engine is running. |  |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P0122 P0123 P0222 P0223 P0227 P0228 P1239 P2132 P2133 P2135 | Throttle position sensor | The ECM controls the electric throttle control actuator in regulating the throttle opening in order for the idle position to be within +10 degrees. The ECM regulates the opening speed of the throttle valve to be slower than the normal condition. So, the acceleration will be poor. |  |
| P0643 | Sensor power supply | ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring. |  |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P1233 P2101 | Electric throttle control function | ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring. |  |
| P1236 P2118 | Throttle control motor | ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring. |  |
| P1238 P2119 | Electric throttle control actuator | (When electric throttle control actuator does not function properly due to the return spring malfunction:) ECM controls the electric throttle actuator by regulating the throttle opening around the idle position. The engine speed will not rise more than 2,000 rpm. |  |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P1238 P2119 | Electric throttle control actuator | (When throttle valve opening angle in fail-safe mode is not in specified range:) ECM controls the electric throttle control actuator by regulating the throttle opening to 20 degrees or less. |  |
| P1238 P2119 | Electric throttle control actuator | (When ECM detects the throttle valve is stuck open:) While the vehicle is driving, it slows down gradually by fuel cut. After the vehicle stops, the engine stalls. The engine can restart in N or P (A/T), Neutral (M/T) position, and engine speed will not exceed 1,000 rpm or more. |  |

# [EC-89] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| DTC No. | Detected items | Engine operating condition in fail-safe mode |  |
|---|---|---|---|
| P1290 P2100 P2103 | Throttle control motor relay | ECM stops the electric throttle control actuator control, throttle valve is maintained at a fixed opening (approx. 5 degrees) by the return spring. |  |
| P2122 P2123 P2127 P2128 P2138 | Accelerator pedal position sensor | The ECM controls the electric throttle control actuator in regulating the throttle opening in order for the idle position to be within +10 degrees. The ECM regulates the opening speed of the throttle valve to be slower than the normal condition. So, the acceleration will be poor. |  |

# [EC-90] TROUBLE DIAGNOSIS › Fail-safe Chart (continued) — 2007 350Z service manual, Engine Control System

• When there is an open circuit on MIL circuit, the ECM cannot warn the driver by lighting up MIL when there is malfunction on engine control system. Therefore, when electrical controlled throttle and part of ECM related diagnoses are continuously detected as NG for 5 trips, ECM warns the driver that engine control system malfunctions and MIL circuit is open by means of operating fail-safe function. The fail-safe function also operates when above diagnoses except MIL circuit are detected and demands the driver to repair the malfunction.
  Engine operating condition in fail-safe mode    Engine speed will not rise more than 2,500 rpm due to the fuel cut

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM — 2007 350Z service manual, Engine Control System

Chart written out as text. The numbers are the order of inspection: check 1 first.
**By symptom:**
• **HARD/NO START/RESTART (EXCP. HA)** (code AA) — check order 1: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 2: Power supply and ground circuit (EC-142); check order 3: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44), Incorrect idle speed adjustment (EC-71), Incorrect ignition timing adjustment (EC-71).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **ENGINE STALL** (code AB) — check order 1: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 2: Power supply and ground circuit (EC-142); check order 3: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44), Incorrect idle speed adjustment (EC-71), Incorrect ignition timing adjustment (EC-71).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **HESITATION/SURGING/FLAT SPOT** (code AC) — check order 1: Incorrect ignition timing adjustment (EC-71); check order 2: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 3: Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **SPARK KNOCK/DETONATION** (code AD) — check order 1: Incorrect ignition timing adjustment (EC-71); check order 2: Ignition circuit (EC-698); check order 3: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **LACK OF POWER/POOR ACCELERATION** (code AE) — check order 1: Incorrect ignition timing adjustment (EC-71); check order 2: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Ignition circuit (EC-698); check order 3: Electric throttle control actuator (EC-561, EC-580), Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).
• **HIGH IDLE/LOW IDLE** (code AF) — check order 1: Incorrect idle speed adjustment (EC-71); check order 2: Electric throttle control actuator (EC-561, EC-580); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **ROUGH IDLE/HUNTING** (code AG) — check order 1: Incorrect idle speed adjustment (EC-71), Incorrect ignition timing adjustment (EC-71); check order 2: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 3: Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **IDLING VIBRATION** (code AH) — check order 1: Incorrect idle speed adjustment (EC-71), Incorrect ignition timing adjustment (EC-71); check order 2: Fuel pump circuit (EC-691), Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 3: Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).
• **SLOW/NO RETURN TO IDLE** (code AJ) — check order 1: Incorrect idle speed adjustment (EC-71); check order 2: Electric throttle control actuator (EC-561, EC-580); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **OVERHEATS/WATER TEMPERATURE HIGH** (code AK) — check order 2: Power supply and ground circuit (EC-142).
• **EXCESSIVE FUEL CONSUMPTION** (code AL) — check order 1: Incorrect idle speed adjustment (EC-71), Incorrect ignition timing adjustment (EC-71); check order 2: Fuel injector circuit (EC-686), Electric throttle control actuator (EC-561, EC-580), Ignition circuit (EC-698); check order 3: Fuel pump circuit (EC-691), Power supply and ground circuit (EC-142); check order 4: Fuel pressure regulator system (EC-80), Evaporative emission system (EC-33), Positive crankcase ventilation system (EC-44).
• **EXCESSIVE OIL CONSUMPTION** (code AM) — check order 1: Positive crankcase ventilation system (EC-44).

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **BATTERY DEAD (UNDER CHARGE)** (code HA) — check order 2: Fuel pump circuit (EC-691), Electric throttle control actuator (EC-561, EC-580).
**By system or part:**
• Fuel: Fuel pump circuit (EC-691): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; EXCESSIVE FUEL CONSUMPTION = 3; BATTERY DEAD (UNDER CHARGE) = 2.
• Fuel: Fuel pressure regulator system (EC-80): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 4; SPARK KNOCK/DETONATION = 4; LACK OF POWER/POOR ACCELERATION = 4; HIGH IDLE/LOW IDLE = 4; ROUGH IDLE/HUNTING = 4; IDLING VIBRATION = 4; SLOW/NO RETURN TO IDLE = 4; EXCESSIVE FUEL CONSUMPTION = 4.

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Fuel: Fuel injector circuit (EC-686): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; EXCESSIVE FUEL CONSUMPTION = 2.
• Fuel: Evaporative emission system (EC-33): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 4; SPARK KNOCK/DETONATION = 4; LACK OF POWER/POOR ACCELERATION = 4; HIGH IDLE/LOW IDLE = 4; ROUGH IDLE/HUNTING = 4; IDLING VIBRATION = 4; SLOW/NO RETURN TO IDLE = 4; EXCESSIVE FUEL CONSUMPTION = 4.

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Air: Positive crankcase ventilation system (EC-44): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 4; SPARK KNOCK/DETONATION = 4; LACK OF POWER/POOR ACCELERATION = 4; HIGH IDLE/LOW IDLE = 4; ROUGH IDLE/HUNTING = 4; IDLING VIBRATION = 4; SLOW/NO RETURN TO IDLE = 4; EXCESSIVE FUEL CONSUMPTION = 4; EXCESSIVE OIL CONSUMPTION = 1.
• Air: Incorrect idle speed adjustment (EC-71): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 3; HIGH IDLE/LOW IDLE = 1; ROUGH IDLE/HUNTING = 1; IDLING VIBRATION = 1; SLOW/NO RETURN TO IDLE = 1; EXCESSIVE FUEL CONSUMPTION = 1.

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Air: Electric throttle control actuator (EC-561, EC-580): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 3; HIGH IDLE/LOW IDLE = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; SLOW/NO RETURN TO IDLE = 2; EXCESSIVE FUEL CONSUMPTION = 2; BATTERY DEAD (UNDER CHARGE) = 2.
• Ignition: Incorrect ignition timing adjustment (EC-71): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 1; SPARK KNOCK/DETONATION = 1; LACK OF POWER/POOR ACCELERATION = 1; ROUGH IDLE/HUNTING = 1; IDLING VIBRATION = 1; EXCESSIVE FUEL CONSUMPTION = 1.

# [EC-90] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Ignition: Ignition circuit (EC-698): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 2; LACK OF POWER/POOR ACCELERATION = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; EXCESSIVE FUEL CONSUMPTION = 2.
• Power supply and ground circuit (EC-142): HARD/NO START/RESTART (EXCP. HA) = 2; ENGINE STALL = 2; HESITATION/SURGING/FLAT SPOT = 3; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 3; ROUGH IDLE/HUNTING = 3; IDLING VIBRATION = 3; OVERHEATS/WATER TEMPERATURE HIGH = 2; EXCESSIVE FUEL CONSUMPTION = 3.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

Chart written out as text. The numbers are the order of inspection: check 1 first.
**By symptom:**
• **HARD/NO START/RESTART (EXCP. HA)** (code AA) — check order 1: Mass air flow sensor circuit (EC-197, EC-208); check order 2: Crankshaft position sensor (POS) circuit (EC-386), ECM (EC-508, EC-512), Air conditioner circuit (ATC-33); check order 3: Camshaft position sensor (PHASE) circuit (EC-394).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **ENGINE STALL** (code AB) — check order 1: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582); check order 2: Crankshaft position sensor (POS) circuit (EC-386), Camshaft position sensor (PHASE) circuit (EC-394), Vehicle speed signal circuit (EC-496), Power steering pressure sensor circuit (EC-502), ECM (EC-508, EC-512), Refrigerant pressure sensor circuit (EC-710), Air conditioner circuit (ATC-33); check order 3: Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **HESITATION/SURGING/FLAT SPOT** (code AC) — check order 2: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582), Knock sensor circuit (EC-379), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160); check order 3: Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650), Vehicle speed signal circuit (EC-496), ECM (EC-508, EC-512), Park/neutral position (PNP) switch circuit (EC-520), Air conditioner circuit (ATC-33); check order 4: VDC/TCS/ABS control unit ABS actuator and electric unit (control unit) (BRC-82, BRC-42).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **SPARK KNOCK/DETONATION** (code AD) — check order 2: Mass air flow sensor circuit (EC-197, EC-208), Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650); check order 3: Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), ECM (EC-508, EC-512), Air conditioner circuit (ATC-33).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **LACK OF POWER/POOR ACCELERATION** (code AE) — check order 1: Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160); check order 2: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582); check order 3: Vehicle speed signal circuit (EC-496), ECM (EC-508, EC-512), Park/neutral position (PNP) switch circuit (EC-520), Air conditioner circuit (ATC-33).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **HIGH IDLE/LOW IDLE** (code AF) — check order 2: Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582), Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650); check order 3: Engine coolant temperature sensor circuit (EC-223, EC-239), ECM (EC-508, EC-512), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160), Refrigerant pressure sensor circuit (EC-710), Air conditioner circuit (ATC-33).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **ROUGH IDLE/HUNTING** (code AG) — check order 2: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160); check order 3: Power steering pressure sensor circuit (EC-502), ECM (EC-508, EC-512), Park/neutral position (PNP) switch circuit (EC-520), Electrical load signal circuit (EC-684), Air conditioner circuit (ATC-33).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **IDLING VIBRATION** (code AH) — check order 2: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160); check order 3: Power steering pressure sensor circuit (EC-502), ECM (EC-508, EC-512), Park/neutral position (PNP) switch circuit (EC-520), Air conditioner circuit (ATC-33).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **SLOW/NO RETURN TO IDLE** (code AJ) — check order 2: Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582), Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650); check order 3: Engine coolant temperature sensor circuit (EC-223, EC-239), ECM (EC-508, EC-512), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160), Refrigerant pressure sensor circuit (EC-710), Air conditioner circuit (ATC-33).
• **OVERHEATS/WATER TEMPERATURE HIGH** (code AK) — check order 3: ECM (EC-508, EC-512).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **EXCESSIVE FUEL CONSUMPTION** (code AL) — check order 2: Mass air flow sensor circuit (EC-197, EC-208), Engine coolant temperature sensor circuit (EC-223, EC-239), Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659), Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582); check order 3: Knock sensor circuit (EC-379), Vehicle speed signal circuit (EC-496), ECM (EC-508, EC-512), Intake valve timing control solenoid valve circuit (EC-183), Exhaust valve timing control magnet retarder circuit (EC-160), Park/neutral position (PNP) switch circuit (EC-520), Air conditioner circuit (ATC-33); check order 4: Refrigerant pressure sensor circuit (EC-710).

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• **BATTERY DEAD (UNDER CHARGE)** (code HA) — check order 2: Air conditioner circuit (ATC-33).
**By system or part:**
• Mass air flow sensor circuit (EC-197, EC-208): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 2; LACK OF POWER/POOR ACCELERATION = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; EXCESSIVE FUEL CONSUMPTION = 2.
• Engine coolant temperature sensor circuit (EC-223, EC-239): ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 2; HIGH IDLE/LOW IDLE = 3; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; SLOW/NO RETURN TO IDLE = 3; EXCESSIVE FUEL CONSUMPTION = 2.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Air fuel ratio (A/F) sensor 1 circuit (EC-165, EC-248 , EC-257 , EC-266 , EC-275 , EC-659): ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; EXCESSIVE FUEL CONSUMPTION = 2.
• Throttle position sensor circuit (EC-229, EC-361 , EC-557 , EC-559 , EC-582): ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 2; LACK OF POWER/POOR ACCELERATION = 2; HIGH IDLE/LOW IDLE = 2; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; SLOW/NO RETURN TO IDLE = 2; EXCESSIVE FUEL CONSUMPTION = 2.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Accelerator pedal position sensor circuit (EC-514, EC-633 , EC-641 , EC-650): HESITATION/SURGING/FLAT SPOT = 3; SPARK KNOCK/DETONATION = 2; LACK OF POWER/POOR ACCELERATION = 1; HIGH IDLE/LOW IDLE = 2; SLOW/NO RETURN TO IDLE = 2.
• Knock sensor circuit (EC-379): HESITATION/SURGING/FLAT SPOT = 2; EXCESSIVE FUEL CONSUMPTION = 3.
• Crankshaft position sensor (POS) circuit (EC-386): HARD/NO START/RESTART (EXCP. HA) = 2; ENGINE STALL = 2.
• Camshaft position sensor (PHASE) circuit (EC-394): HARD/NO START/RESTART (EXCP. HA) = 3; ENGINE STALL = 2.
• Vehicle speed signal circuit (EC-496): ENGINE STALL = 2; HESITATION/SURGING/FLAT SPOT = 3; LACK OF POWER/POOR ACCELERATION = 3; EXCESSIVE FUEL CONSUMPTION = 3.
• Power steering pressure sensor circuit (EC-502): ENGINE STALL = 2; ROUGH IDLE/HUNTING = 3; IDLING VIBRATION = 3.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• ECM (EC-508, EC-512): HARD/NO START/RESTART (EXCP. HA) = 2; ENGINE STALL = 2; HESITATION/SURGING/FLAT SPOT = 3; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 3; HIGH IDLE/LOW IDLE = 3; ROUGH IDLE/HUNTING = 3; IDLING VIBRATION = 3; SLOW/NO RETURN TO IDLE = 3; OVERHEATS/WATER TEMPERATURE HIGH = 3; EXCESSIVE FUEL CONSUMPTION = 3.
• Intake valve timing control solenoid valve circuit (EC-183): ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 2; LACK OF POWER/POOR ACCELERATION = 1; HIGH IDLE/LOW IDLE = 3; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; SLOW/NO RETURN TO IDLE = 3; EXCESSIVE FUEL CONSUMPTION = 3.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Exhaust valve timing control magnet retarder circuit (EC-160): ENGINE STALL = 3; HESITATION/SURGING/FLAT SPOT = 2; LACK OF POWER/POOR ACCELERATION = 1; HIGH IDLE/LOW IDLE = 3; ROUGH IDLE/HUNTING = 2; IDLING VIBRATION = 2; SLOW/NO RETURN TO IDLE = 3; EXCESSIVE FUEL CONSUMPTION = 3.
• Park/neutral position (PNP) switch circuit (EC-520): HESITATION/SURGING/FLAT SPOT = 3; LACK OF POWER/POOR ACCELERATION = 3; ROUGH IDLE/HUNTING = 3; IDLING VIBRATION = 3; EXCESSIVE FUEL CONSUMPTION = 3.
• Refrigerant pressure sensor circuit (EC-710): ENGINE STALL = 2; HIGH IDLE/LOW IDLE = 3; SLOW/NO RETURN TO IDLE = 3; EXCESSIVE FUEL CONSUMPTION = 4.
• Electrical load signal circuit (EC-684): ROUGH IDLE/HUNTING = 3.

# [EC-91] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — BASIC ENGINE CONTROL SYSTEM (continued) — 2007 350Z service manual, Engine Control System

• Air conditioner circuit (ATC-33): HARD/NO START/RESTART (EXCP. HA) = 2; ENGINE STALL = 2; HESITATION/SURGING/FLAT SPOT = 3; SPARK KNOCK/DETONATION = 3; LACK OF POWER/POOR ACCELERATION = 3; HIGH IDLE/LOW IDLE = 3; ROUGH IDLE/HUNTING = 3; IDLING VIBRATION = 3; SLOW/NO RETURN TO IDLE = 3; EXCESSIVE FUEL CONSUMPTION = 3; BATTERY DEAD (UNDER CHARGE) = 2.
• VDC/TCS/ABS control unit ABS actuator and electric unit (control unit) (BRC-82, BRC-42): HESITATION/SURGING/FLAT SPOT = 4.
1 - 6: The numbers refer to the order of inspection. (continued on next page)

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER — 2007 350Z service manual, Engine Control System

Chart written out as text. The numbers are the order of inspection: check 1 first.
**By symptom:**

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **HARD/NO START/RESTART (EXCP. HA)** (code AA) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 3: Starter circuit (SC-8); check order 4: Park/neutral position (PNP) switch (MT-11 or AT-102); check order 5: Fuel tank (FL-10), Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Signal plate (EM-107), Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **ENGINE STALL** (code AB) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 5: Fuel tank (FL-10), Fuel piping (EM-34), Vapor lock (—), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **HESITATION/SURGING/FLAT SPOT** (code AC) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **SPARK KNOCK/DETONATION** (code AD) — check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **LACK OF POWER/POOR ACCELERATION** (code AE) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **HIGH IDLE/LOW IDLE** (code AF) — check order 5: Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **ROUGH IDLE/HUNTING** (code AG) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **IDLING VIBRATION** (code AH) — check order 1: Battery (SC-4), Generator circuit (SC-20); check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **SLOW/NO RETURN TO IDLE** (code AJ) — check order 5: Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20).
• **OVERHEATS/WATER TEMPERATURE HIGH** (code AK) — check order 4: Cylinder head gasket (EM-89).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **EXCESSIVE FUEL CONSUMPTION** (code AL) — check order 1: Battery (SC-4), Generator circuit (SC-20), Starter circuit (SC-8), Signal plate (EM-107), Park/neutral position (PNP) switch (MT-11 or AT-102); check order 5: Fuel piping (EM-34), Valve deposit (—), Poor fuel (Heavy weight gasoline, Low octane) (—), Air duct (EM-15), Air cleaner (EM-15), Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15), Electric throttle control actuator (EM-17), Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20), Cylinder head (EM-89), Cylinder head gasket (EM-89); check order 6: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107), Connecting rod (EM-107), Bearing (EM-107), Crankshaft (EM-107).

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• **EXCESSIVE OIL CONSUMPTION** (code AM) — check order 3: Cylinder head gasket (EM-89); check order 4: Cylinder block (EM-107), Piston (EM-107), Piston ring (EM-107).
• **BATTERY DEAD (UNDER CHARGE)** (code HA) — check order 1: Battery (SC-4), Generator circuit (SC-20).
**By system or part:**
• Fuel: Fuel tank (FL-10): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5.
• Fuel: Fuel piping (EM-34): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Fuel: Vapor lock (—): ENGINE STALL = 5.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Fuel: Valve deposit (—): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Fuel: Poor fuel (Heavy weight gasoline, Low octane) (—): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Air: Air duct (EM-15): ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Air: Air cleaner (EM-15): ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Air: Air leakage from air duct (Mass air flow sensor — electric throttle control actuator) (EM-15): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; HIGH IDLE/LOW IDLE = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; SLOW/NO RETURN TO IDLE = 5; EXCESSIVE FUEL CONSUMPTION = 5.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Air: Electric throttle control actuator (EM-17): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; HIGH IDLE/LOW IDLE = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; SLOW/NO RETURN TO IDLE = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Air: Air leakage from intake manifold/ Collector/Gasket (EM-17, EM-20): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; HIGH IDLE/LOW IDLE = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; SLOW/NO RETURN TO IDLE = 5; EXCESSIVE FUEL CONSUMPTION = 5.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Cranking: Battery (SC-4): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 1; LACK OF POWER/POOR ACCELERATION = 1; ROUGH IDLE/HUNTING = 1; IDLING VIBRATION = 1; EXCESSIVE FUEL CONSUMPTION = 1; BATTERY DEAD (UNDER CHARGE) = 1.
• Cranking: Generator circuit (SC-20): HARD/NO START/RESTART (EXCP. HA) = 1; ENGINE STALL = 1; HESITATION/SURGING/FLAT SPOT = 1; LACK OF POWER/POOR ACCELERATION = 1; ROUGH IDLE/HUNTING = 1; IDLING VIBRATION = 1; EXCESSIVE FUEL CONSUMPTION = 1; BATTERY DEAD (UNDER CHARGE) = 1.
• Cranking: Starter circuit (SC-8): HARD/NO START/RESTART (EXCP. HA) = 3; EXCESSIVE FUEL CONSUMPTION = 1.
• Cranking: Signal plate (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; EXCESSIVE FUEL CONSUMPTION = 1.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Cranking: Park/neutral position (PNP) switch (MT-11 or AT-102): HARD/NO START/RESTART (EXCP. HA) = 4; EXCESSIVE FUEL CONSUMPTION = 1.
• Engine: Cylinder head (EM-89): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; EXCESSIVE FUEL CONSUMPTION = 5.
• Engine: Cylinder head gasket (EM-89): HARD/NO START/RESTART (EXCP. HA) = 5; ENGINE STALL = 5; HESITATION/SURGING/FLAT SPOT = 5; SPARK KNOCK/DETONATION = 5; LACK OF POWER/POOR ACCELERATION = 5; ROUGH IDLE/HUNTING = 5; IDLING VIBRATION = 5; OVERHEATS/WATER TEMPERATURE HIGH = 4; EXCESSIVE FUEL CONSUMPTION = 5; EXCESSIVE OIL CONSUMPTION = 3.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Engine: Cylinder block (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6; EXCESSIVE OIL CONSUMPTION = 4.
• Engine: Piston (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6; EXCESSIVE OIL CONSUMPTION = 4.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Engine: Piston ring (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6; EXCESSIVE OIL CONSUMPTION = 4.
• Engine: Connecting rod (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6.
• Engine: Bearing (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6.

# [EC-92] TROUBLE DIAGNOSIS › Symptom Matrix Chart › SYSTEM — ENGINE MECHANICAL & OTHER (continued) — 2007 350Z service manual, Engine Control System

• Engine: Crankshaft (EM-107): HARD/NO START/RESTART (EXCP. HA) = 6; ENGINE STALL = 6; HESITATION/SURGING/FLAT SPOT = 6; SPARK KNOCK/DETONATION = 6; LACK OF POWER/POOR ACCELERATION = 6; ROUGH IDLE/HUNTING = 6; IDLING VIBRATION = 6; EXCESSIVE FUEL CONSUMPTION = 6.
