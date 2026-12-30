# [EC-691 to EC-697] FUEL PUMP — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-691 to EC-697 (EC.pdf pages 691–697), Revision: 2006 November.

In this file: Description (EC-691); CONSULT-III Reference Value in Data Monitor Mode (EC-691); Wiring Diagram (EC-692); Diagnostic Procedure (EC-693); Component Inspection (EC-697); Removal and Installation (EC-697).

# [EC-691] FUEL PUMP — 2007 350Z service manual, Engine Control System

FUEL PUMP    PFP:17042

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-691] FUEL PUMP › Description › SYSTEM DESCRIPTION — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM Function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) Camshaft position sensor (PHASE) | Engine speed* | Fuel pump control | Fuel pump relay |
| Battery | Battery voltage* | Fuel pump control | Fuel pump relay |

*: ECM determines the start signal status by the signals of engine speed and battery voltage.
The ECM activates the fuel pump for several seconds after the ignition switch is turned ON to improve engine startability. If the ECM receives a engine speed signal from the camshaft position sensor (PHASE), it knows that the engine is rotating, and causes the pump to operate. If the engine speed signal is not received when the ignition switch is ON, the engine stalls. The ECM stops pump operation and prevents battery discharging, thereby improving safety. The ECM does not directly drive the fuel pump. It controls the ON/OFF fuel pump relay, which in turn controls the fuel pump.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-691] FUEL PUMP › Description › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

| Condition | Fuel pump operation |
|---|---|
| Ignition switch: ON | Operates for 1 second. |
| Engine running or cranking | Operates. |
| Engine: Stopped | Stops in 1.5 seconds. |
| Except as shown above | Stops. |

**COMPONENT DESCRIPTION**
A turbine type design fuel pump is used in the fuel tank.
[Figure PBIB2707E.]
        1 : Fuel level sensor unit and fuel pump
        2 : Fuel pressure regulator
        3 : Fuel tank temperature sensor

# [EC-691] FUEL PUMP › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference values.

| MONITOR ITEM | CONDITION | SPECIFICATION |
|---|---|---|
| FUEL PUMP RLY | • For 1 second after turning ignition switch ON • Engine running or cranking | ON |
| FUEL PUMP RLY | • Except above conditions | OFF |

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-692] FUEL PUMP › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1679E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-F/PUMP-01; IGNITION SWITCH; ON OR START; : DETECTABLE LINE FOR DTC; : NON-DETECTABLE LINE FOR DTC; : COUPE MODELS; 15A; IPDM E/R; RS; : ROADSTER MODELS; 81; (INTELLIGENT; POWER; REFER TO PG-POWER.; DISTRIBUTION; FUEL; MODULE; PUMP; ENGINE ROOM); RELAY; E8; 40; 39; L/W; B/Y; E107; B3; E10; FUEL LEVEL; F1; SENSOR; CONDENSER; UNIT AND; B26; FUEL PUMP; (FUEL PUMP); B27; B43; T1; CP; D102; B39; B61; T23; 22;

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-692] FUEL PUMP › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1679E, text continued: FPR; ECM; D105; B6; B5; 13; 17; 21; 25; 29; 33; 37; 41; 45; 36; 35; 34; 10; 14; 18; 26; 30; 38; 42; 46; 44; 43; 4241; H.S.; 11; 15; 19; 23; 27; 31; 47; F110; GY; 12; 16; 20; 24; 28; 32; 48.]

# [EC-693] FUEL PUMP › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

Specification data are reference values and are measured between each terminal and ground.
**CAUTION:**
**Do not use ECM ground terminals when measuring input/output voltage. Doing so may result in damage to the ECM's transistor. Use a ground other than ECM terminals, such as the ground.**

| TER- MINAL NO. | WIRE COLOR | ITEM | CONDITION | DATA (DC Voltage) |
|---|---|---|---|---|
| 22 | L/W | Fuel pump relay | [Ignition switch: ON] • For 1 second after turning ignition switch ON [Engine is running] | 0 - 1.5V |
| 22 | L/W | Fuel pump relay | [Ignition switch: ON] • More than 1 second after turning ignition switch ON. | BATTERY VOLTAGE (11 - 14V) |

# [EC-693] FUEL PUMP › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

1. Turn ignition switch ON.
2. Pinch fuel feed hose (1) with two fingers.
[Figure PBIB3524E.]
        **Fuel pressure pulsation should be felt on the fuel feed hose for 1 second after ignition switch is turned ON.**
OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-693] FUEL PUMP › Diagnostic Procedure › 2. CHECK FUEL PUMP POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Turn ignition switch ON.
4. Check voltage between ECM terminal 22 and ground with CON- SULT-III or tester.
[Figure PBIB3583E. Text in the figure: C酒; H.S..]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 5.
  NG    >> GO TO 3.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-694] FUEL PUMP › Diagnostic Procedure › 3. CHECK FUEL PUMP POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Disconnect IPDM E/R harness connector E8.
2. Check harness continuity between IPDM E/R terminal 40 and ECM terminal 22. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> GO TO 15.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-694] FUEL PUMP › Diagnostic Procedure › 4. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E10, F1
• Harness for open or short between IPDM E/R and ECM
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-694] FUEL PUMP › Diagnostic Procedure › 5. CHECK CONDENSER POWER SUPPLY CIRCUIT-I — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Reconnect all harness connectors disconnected.
3. Disconnect condenser harness connector.
4. Turn ignition switch ON.
5. Check voltage between condenser terminal 1 and ground with CONSULT-III or tester.
[Figure PBIB0624E. Text in the figure: DISCONNECT; T.S..]
        **Voltage:    Battery voltage should exist for 1 sec-**
          **ond after ignition switch is turned ON.**
OK or NG
  OK    >> GO TO 9.
  NG    >> GO TO 6.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-694] FUEL PUMP › Diagnostic Procedure › 6. CHECK 15A FUSE — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect 15A fuse.
3. Check 15A fuse.
OK or NG
  OK    >> GO TO 7.
  NG    >> Replace fuse.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-695] FUEL PUMP › Diagnostic Procedure › 7. CHECK CONDENSER POWER SUPPLY CIRCUIT-II — 2007 350Z service manual, Engine Control System

1. Disconnect IPDM E/R harness connector E8.
2. Check harness continuity between IPDM E/R terminal 39 and condenser terminal 1. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 15.
  NG    >> GO TO 8.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-695] FUEL PUMP › Diagnostic Procedure › 8. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors E107, B3
• Harness for open or short between IPDM E/R and condenser
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-695] FUEL PUMP › Diagnostic Procedure › 9. CHECK CONDENSER GROUND CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check harness continuity between condenser terminal 2 and ground. Refer to Wiring Diagram.
        **Continuity should exist.**
3. Also check harness for short to power.
OK or NG
  OK    >> GO TO 11.
  NG    >> GO TO 10

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-695] FUEL PUMP › Diagnostic Procedure › 10. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connectors B43, T1 (Coupe models)
• Harness connectors B39, D102 (Coupe models)
• Harness connectors B61, T23 (Roadster models)
• Harness for open or short between condenser and ground
        >> Repair open circuit or short to power in harness or connectors.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-695] FUEL PUMP › Diagnostic Procedure › 11. CHECK CONDENSER — 2007 350Z service manual, Engine Control System

Refer to EC-697, "Component Inspection" . OK or NG
  OK    >> GO TO 12.
  NG    >> Replace condenser.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-696] FUEL PUMP › Diagnostic Procedure › 12. CHECK FUEL PUMP POWER SUPPLY AND GROUND CIRCUIT FOR OPEN AND SHORT — 2007 350Z service manual, Engine Control System

1. Disconnect “fuel level sensor unit and fuel pump” harness connector.
[Figure PBIB1665E. Text in the figure: View with glove box tray and; inspection hole cover removed; Fuel level sensor unit and; Front; fuel pump harness connector; 11V.]
2. Disconnect harness connectors E107, B3.
3. Check harness continuity between the following; “fuel level sensor unit and fuel pump” terminal 1 and harness connector B3 terminal 4, “fuel level sensor unit and fuel pump” terminal 3 and ground. Refer to Wiring Diagram.
        **Continuity should exist.**
4. Also check harness for short to ground and short to power.
OK or NG
  OK    >> GO TO 14.
  NG    >> GO TO 13.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-696] FUEL PUMP › Diagnostic Procedure › 13. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Harness connector B3
• Harness connectors B43, T1 (Coupe models)
• Harness connectors B39, D102 (Coupe models)
• Harness connectors B61, T23 (Roadster models)
• Harness for open or short between “fuel level sensor unit and fuel pump” and harness connector B3
• Harness for open or short between “fuel level sensor unit and fuel pump” and ground
        >> Repair open circuit or short to ground or short to power in harness or connectors.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-696] FUEL PUMP › Diagnostic Procedure › 14. CHECK FUEL PUMP — 2007 350Z service manual, Engine Control System

Refer to EC-697, "Component Inspection" . OK or NG
  OK    >> GO TO 15.
  NG    >> Replace “fuel level sensor unit and fuel pump”.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-696] FUEL PUMP › Diagnostic Procedure › 15. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" . OK or NG
  OK    >> Replace IPDM E/R.
  NG    >> Repair or replace harness or connectors.

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-697] FUEL PUMP › Component Inspection › FUEL PUMP — 2007 350Z service manual, Engine Control System

1. Disconnect “fuel level sensor unit and fuel pump” harness connector.
2. Check resistance between “fuel level sensor unit and fuel pump” terminals 1 and 3.
[Figure SEC918C. Text in the figure: DISCONNECT; T.S.; 12345.]
        **Resistance: 0.2 - 5.0Ω [at 25°C (77°F)]**
**CONDENSER**
1. Disconnect condenser harness connector.
2. Check resistance between condenser terminals 1 and 2.
[Figure PBIB0794E. Text in the figure: DISCONNECT; T.S..]
        **Resistance: Above 1 MΩ [at 25°C (77°F)]**

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.

# [EC-697] FUEL PUMP › Removal and Installation › FUEL PUMP — 2007 350Z service manual, Engine Control System

Refer to FL-4, "FUEL LEVEL SENSOR UNIT, FUEL FILTER AND FUEL PUMP ASSEMBLY" .

Everyday words: fuel pump won't prime, no fuel pressure, fuel pump test ohms.
