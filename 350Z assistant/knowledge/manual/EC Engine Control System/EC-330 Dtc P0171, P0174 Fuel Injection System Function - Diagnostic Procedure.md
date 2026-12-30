# [EC-330 to EC-333] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION — Diagnostic Procedure — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-330 to EC-333 (EC.pdf pages 330–333), parts group 16600, Revision: 2006 November. Part 2 of 2 of the topic “DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION”.

In this file: Diagnostic Procedure (EC-330).

# [EC-330] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 1. CHECK EXHAUST GAS LEAK — 2007 350Z service manual, Engine Control System

1. Start engine and run it at idle.
2. Listen for an exhaust gas leak before three way catalyst 1.
[Figure PBIB1922E. Text in the figure: Three way catalyst 1; Three way catalyst 2; Muffler; A/F sensor 1; HO2S2; To exhaust; manifold; : Exhaust gas.]
OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace.

# [EC-330] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 2. CHECK FOR INTAKE AIR LEAK — 2007 350Z service manual, Engine Control System

1. Listen for an intake air leak after the mass air flow sensor.
2. Check PCV hose connection.
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace.

# [EC-331] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 3. CHECK A/F SENSOR 1 INPUT SIGNAL CIRCUIT — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect corresponding A/F sensor 1 harness connector.
[Figure PBIB3516E.]
  1. A/F sensor 1 harness connector    2. A/Fsensor 1 harness connector
        (bank 1)    (bank 2)
      [white arrow]: Vehicle front
3. Disconnect ECM harness connector.
4. Check harness continuity between the following terminals. Refer to Wiring Diagram.

|  | A/F sensor 1 terminal | ECM terminal |
|---|---|---|
| Bank 1 | 1 | 57 |
| Bank 1 | 2 | 61 |
| Bank 2 | 1 | 65 |
| Bank 2 | 2 | 66 |

        **Continuity should exist.**
5. Check harness continuity between the following terminals and ground. Refer to Wiring Diagram.

| Bank 1 |  | Bank 2 |  |
|---|---|---|---|
| A/F sensor 1 terminal | ECM terminal | A/F sensor 1 terminal | ECM terminal |
| 1 | 57 | 1 | 65 |
| 2 | 61 | 2 | 66 |

        **Continuity should not exist.**
6. Also check harness for short to power.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair open circuit or short to ground or short to power in harness or connectors.

# [EC-331] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 4. CHECK FUEL PRESSURE — 2007 350Z service manual, Engine Control System

1. Release fuel pressure to zero. Refer to EC-79, "FUEL PRESSURE RELEASE" .
2. Install fuel pressure gauge and check fuel pressure. Refer to EC-80, "FUEL PRESSURE CHECK" .
        **At idling: Approximately 350 kPa (3.57 kg/cm² , 51 psi)**
OK or NG
  OK    >> GO TO 6.
  NG    >> GO TO 5.

# [EC-332] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 5. DETECT MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

Check the following.
• Fuel pump and circuit (Refer to EC-691, "FUEL PUMP" .)
• Fuel pressure regulator (Refer to EC-80, "FUEL PRESSURE CHECK" )
• Fuel lines (Refer to FL-3, "Checking Fuel Lines" .)
• Fuel filter for clogging
        >> Repair or replace.

# [EC-332] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 6. CHECK MASS AIR FLOW SENSOR — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Install all removed parts.
2. Start engine and warm it up normal temperature.
3. Check “MASS AIR FLOW” in “DATA MONITOR” mode with CONSULT-III.
        **2.0 - 6.0 g·m/sec:    at idling**
        **7.0 - 20.0 g·m/sec:    at 2,500 rpm**
  **With GST**
1. Install all removed parts.
2. Start engine and warm it up normal temperature.
3. Check mass air flow sensor signal in Service $01 with GST.
        **2.0 - 6.0 g·m/sec:    at idling**
        **7.0 - 20.0 g·m/sec:    at 2,500 rpm**
OK or NG
  OK    >> GO TO 7.
  NG    >> Check connectors for rusted terminals or loose connections in the mass air flow sensor circuit or
          ground. Refer to EC-197, "DTC P0101, P010B MAF SENSOR" .

# [EC-332] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 7. CHECK FUNCTION OF FUEL INJECTOR — 2007 350Z service manual, Engine Control System

**With CONSULT-III**
1. Start engine.
2. Perform “POWER BALANCE” in “ACTIVE TEST” mode with CONSULT-III.
3. Make sure that each circuit produces a momentary engine speed drop.
  **Without CONSULT-III**
1. Start engine and let it idle.
2. Listen to each fuel injector operating sound.
[Figure PBIB3332E. Text in the figure: At idle; Suitable; tool; Click.]
        **Clickng sound should be heard.**
OK or NG
  OK    >> GO TO 8.
  NG    >> Perform trouble diagnosis for FUEL INJECTOR, refer to
          EC-686, "FUEL INJECTOR" .

# [EC-333] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 8. CHECK FUEL INJECTOR — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Confirm that the engine is cooled down and there are no fire hazards near the vehicle.
3. Disconnect all fuel injector harness connectors.
4. Remove fuel injector gallery assembly. Refer to EM-34, "FUEL INJECTOR AND FUEL TUBE" . Keep fuel hose and all fuel injectors connected to fuel injector gallery.
5. For DTC P0171, reconnect fuel injector harness connectors on bank 1. For DTC P0174, reconnect fuel injector harness connectors on bank 2.
6. Disconnect all ignition coil harness connectors.
7. Prepare pans or saucers under each fuel injector.
8. Crank engine for about 3 seconds. For DTC P0171, make sure that fuel sprays out from fuel injectors on bank 1. For DTC P0174, make sure that fuel sprays out from fuel injectors on bank 2.
[Figure PBIB1726E.]
        **Fuel should be sprayed evenly for each fuel injector.**
OK or NG
  OK    >> GO TO 9.
  NG    >> Replace fuel injectors from which fuel does not spray
          out. Always replace O-ring with new ones.

# [EC-333] DTC P0171, P0174 FUEL INJECTION SYSTEM FUNCTION › Diagnostic Procedure › 9. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
