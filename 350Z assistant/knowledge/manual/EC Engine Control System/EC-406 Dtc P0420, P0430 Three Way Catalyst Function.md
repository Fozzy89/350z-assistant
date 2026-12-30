# [EC-406 to EC-410] DTC P0420, P0430 THREE WAY CATALYST FUNCTION — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-406 to EC-410 (EC.pdf pages 406–410), parts group 20905, Revision: 2006 November.

In this file: On Board Diagnosis Logic (EC-406); DTC Confirmation Procedure (EC-406); Overall Function Check (EC-407); Diagnostic Procedure (EC-407).

# [EC-406] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › On Board Diagnosis Logic — 2007 350Z service manual, Engine Control System

The ECM monitors the switching frequency ratio of air fuel ratio (A/F) sensor 1 and heated oxygen sensor 2. A three way catalyst 1 with high oxygen storage capacity will indicate a low switching frequency of heated oxygen sensor 2. As oxygen storage capacity decreases, the heated oxygen sensor 2 switching frequency will increase. When the frequency ratio of air fuel ratio (A/F) sensor 1 and heated oxygen sensor 2 approaches a specified limit value, the three way catalyst 1 malfunction is diagnosed.
[Figure PBIB1923E. Text in the figure: ECM; Muffler; A/F sensor 1; HO2S2; To exhaust; manifold; : Exhaust gas; Three way catalyst 1; Three way catalyst 2.]

# [EC-406] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › On Board Diagnosis Logic (continued) — 2007 350Z service manual, Engine Control System

| DTC No. | Trouble diagnosis name | DTC detecting condition | Possible cause |
|---|---|---|---|
| P0420 0420 (Bank 1) | Catalyst system efficiency below threshold | • Three way catalyst 1 does not operate properly. • Three way catalyst 1 does not have enough oxygen storage capacity. | • Three way catalyst 1 • Exhaust tube • Intake air leaks • Fuel injector • Fuel injector leaks • Spark plug • Improper ignition timing |
| P0430 0430 (Bank 2) | Catalyst system efficiency below threshold | • Three way catalyst 1 does not operate properly. • Three way catalyst 1 does not have enough oxygen storage capacity. | • Three way catalyst 1 • Exhaust tube • Intake air leaks • Fuel injector • Fuel injector leaks • Spark plug • Improper ignition timing |

# [EC-406] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › DTC Confirmation Procedure — 2007 350Z service manual, Engine Control System

**NOTE:**
If DTC Confirmation Procedure has been previously conducted, always turn ignition switch OFF and wait at least 10 seconds before conducting the next test.
**WITH CONSULT-III**
**TESTING CONDITION: Do not hold engine speed for more than the specified minutes below.**
1. Turn ignition switch ON and select “DATA MONITOR” mode with CONSULT-III.
2. Start engine and warm it up to the normal operating temperature.
3. Turn ignition switch OFF and wait at least 10 seconds.
4. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1 minute under no load.
5. Let engine idle for 1 minute.
6. Make sure that “COOLAN TEMP/S” indicates more than 70°C (158°F). If not, warm up engine and go to next step when “COOLAN TEMP/S” indication reaches to 70°C (158°F).
7. Open engine hood.
8. Select “DTC & SRT CONFIRMATION” then “SRT WORK SUPPORT” mode with CONSULT-III.

(NOT THE END: step 9 and the rest are on [EC-406]. Search for them before giving this procedure.)

# [EC-406] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 8 come before this, on [EC-406].)

9. Rev engine up to 2,000 to 3,000 rpm and hold it for 3 consecutive minutes then release the accelerator pedal completely. If “INCMP” of “CATALYST” changed to “CMPLT”, go to step 12.
10. Wait 5 seconds at idle.
11. Rev engine up to 2,000 to 3,000 rpm and maintain it until “INCMP” of “CATALYST” changes to “CMPLT” (It will take approximately 5 minutes). If not “CMPLT”, stop engine and cool it down to less than 70°C (158°F) and then retest from step 1.
12. Select “SELF-DIAG RESULTS” mode with CONSULT-III.

(NOT THE END: step 13 and the rest are on [EC-407]. Search for them before giving this procedure.)

# [EC-407] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › DTC Confirmation Procedure › WITH CONSULT-III (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 12 come before this, on [EC-406].)

13. Confirm that the 1st trip DTC is not detected. If the 1st trip DTC is detected, go to EC-407, "Diagnostic Procedure" .

# [EC-407] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Overall Function Check — 2007 350Z service manual, Engine Control System

Use this procedure to check the overall function of the three way catalyst 1. During this check, a 1st trip DTC might not be confirmed.
**WITH GST**
1. Start engine and warm it up to the normal operating temperature.
2. Turn ignition switch OFF and wait at least 10 seconds.
3. Start engine and keep the engine speed between 3,500 and 4,000 rpm for at least 1 minute under no load.
4. Let engine idle for 1minute.
5. Open engine hood.
6. Set voltmeters probes between ECM terminal 76 [HO2S2 (bank 1) signal], 80 [HO2S2 (bank 2) signal] and ground.
[Figure PBIB3473E. Text in the figure: H.S..]
7. Keep engine speed at 2,500 rpm constant under no load.
8. Make sure that the voltage does not vary for more than 5 seconds. It the voltage fluctuation cycle take less than 5 seconds. Go to EC-407, "Diagnostic Procedure" .
• 1cycle: 0.6 - 1.0 → 0 - 0.3 → 0.6 - 1.0

# [EC-407] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 1. CHECK EXHAUST SYSTEM — 2007 350Z service manual, Engine Control System

Visually check exhaust tubes and muffler for dent. OK or NG
  OK    >> GO TO 2.
  NG    >> Repair or replace.

# [EC-407] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 2. CHECK EXHAUST GAS LEAK — 2007 350Z service manual, Engine Control System

1. Start engine and run it at idle.
2. Listen for an exhaust gas leak before the three way catalyst 1.
[Figure PBIB1922E. Text in the figure: Three way catalyst 1; Three way catalyst 2; Muffler; A/F sensor 1; HO2S2; To exhaust; manifold; : Exhaust gas.]
OK or NG
  OK    >> GO TO 3.
  NG    >> Repair or replace.

# [EC-408] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 3. CHECK INTAKE AIR LEAK — 2007 350Z service manual, Engine Control System

Listen for an intake air leak after the mass air flow sensor. OK or NG
  OK    >> GO TO 4.
  NG    >> Repair or replace.

# [EC-408] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 4. CHECK IGNITION TIMING — 2007 350Z service manual, Engine Control System

Check the following items. Refer to EC-71, "Basic Inspection" .

| Items | Specifications |  |
|---|---|---|
| Target idle speed | A/T | 650 ± 50 rpm (in P or N position) |
| Target idle speed | M/T | 650 ± 50 rpm (in Neutral position) |
| Ignition timing | A/T | 15 ± 5° BTDC (in P or N position) |
| Ignition timing | M/T | 15 ± 5° BTDC (in Neutral position) |

OK or NG
  OK    >> GO TO 5.
  NG    >> Follow the EC-71, "Basic Inspection" .

# [EC-408] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 5. CHECK FUEL INJECTOR — 2007 350Z service manual, Engine Control System

1. Stop engine and turn ignition switch OFF.
2. Disconnect ECM harness connector.
3. Turn ignition switch ON.
4. Check voltage between ECM terminals 81, 82, 85, 86, 89, 90 and ground with CONSULT-III or tester. Refer to Wiring Diagram for fuel injectors, EC-687, "Wiring Diagram" .
[Figure PBIB3569E. Text in the figure: H.S.; 81, 82, 85, 86, 89, 90.]
        **Voltage: Battery voltage**
OK or NG
  OK    >> GO TO 6.
  NG    >> Perform EC-688, "Diagnostic Procedure" .

# [EC-409] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 6. CHECK FUNCTION OF IGNITION COIL-I — 2007 350Z service manual, Engine Control System

**CAUTION:**
**Do the following procedure in the place where ventilation is good without the combustible.**
1. Turn ignition switch OFF.
2. Reconnect ECM harness connector disconnected.
3. Remove fuel pump fuse in IPDM E/R to release fuel pressure.
[Figure PBIB2206E. Text in the figure: View with cowl top cover and IPDM E/R cover removed-; Fuel pump fuse (15A); IPDM E/R.]
    **NOTE:**
    Do not use CONSULT-III to release fuel pressure, or fuel pressure applies again during the following procedure.
4. Start engine.
5. After engine stalls, crank it two or three times to release all fuel pressure.
6. Turn ignition switch OFF.
7. Remove all ignition coil harness connectors to avoid the electrical discharge from the ignition coils.
8. Remove ignition coil and spark plug of the cylinder to be checked.
9. Crank engine for 5 seconds or more to remove combustion gas in the cylinder.
10. Connect spark plug and harness connector to ignition coil.

(NOT THE END: step 11 and the rest are on [EC-409]. Search for them before giving this procedure.)

# [EC-409] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 6. CHECK FUNCTION OF IGNITION COIL-I (continued) — 2007 350Z service manual, Engine Control System

(Steps 1 to 10 come before this, on [EC-409].)

11. Fix ignition coil using a rope etc. with gap of 13 - 17 mm between the edge of the spark plug and grounded metal portion as shown in the figure.
[Figure PBIB2325E. Text in the figure: 13 - 17 mm; Grounded metal portion; (Cylinder head, cylinder block, etc.).]
12. Crank engine for about 3 seconds, and check whether spark is generated between the spark plug and the grounded metal portion.
        **Spark should be generated.**
    **CAUTION:**
    • Do not approach to the spark plug and the ignition coil within 50cm. Be careful not to get an electrical shock while checking, because the electrical discharge voltage becomes 20kV or more.
    • It might cause to damage the ignition coil if the gap of more than 17 mm is taken.
    **NOTE:**
    **When the gap is less than 13 mm, the spark might be generated even if the coil is malfunctioning.**
OK or NG
  OK    >> GO TO 10.
  NG    >> GO TO 7.

# [EC-409] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 7. CHECK FUNCTION OF IGNITION COIL-II — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Disconnect spark plug and connect a known-good spark plug.
3. Crank engine for about 3 seconds, and recheck whether spark is generated between the spark plug and the grounded metal portion.
        **Spark should be generated.**
OK or NG
  OK    >> GO TO 8.
  NG    >> Check ignition coil, power transistor and their circuits. Refer to EC-698, "IGNITION SIGNAL" .

# [EC-410] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 8. CHECK SPARK PLUG — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Check the spark plugs and check for fouling, etc.
[Figure SEF156I.]
OK or NG
  OK    >> GO TO 9.
  NG    >> Repair or replace spark plug (s) with standard type one
          (s). For spark plug type ignition coil. Refer to MA-18, "Changing Spark Plugs (Iridium-Tipped Type)" .

# [EC-410] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 9. CHECK FUNCTION OF IGNITION COIL-III — 2007 350Z service manual, Engine Control System

1. Reconnect the initial spark plugs.
2. Crank engine for about 3 seconds, and recheck whether spark is generated between the spark plug and the grounded portion.
        **Spark should be generated.**
OK or NG
  **OK    >> INSPECTION END**
  NG    >> Replace spark plug(s) with standard type one(s). For spark plug type, refer to MA-18, "Changing
          Spark Plugs (Iridium-Tipped Type)" .

# [EC-410] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 10. CHECK FUEL INJECTOR — 2007 350Z service manual, Engine Control System

1. Turn ignition switch OFF.
2. Remove fuel injector assembly. Refer to EM-34, "FUEL INJECTOR AND FUEL TUBE" . Keep fuel hose and all fuel injectors connected to fuel injector gallery.
3. Disconnect all ignition coil harness connectors.
4. Reconnect all fuel injector harness connectors disconnected.
5. Turn ignition switch ON. Make sure fuel does not drip from fuel injector.
OK or NG
  OK (Does not drip.)>>GO TO 11. NG (Drips.)>>Replace the fuel injector(s) from which fuel is dripping.

# [EC-410] DTC P0420, P0430 THREE WAY CATALYST FUNCTION › Diagnostic Procedure › 11. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
  Trouble is fixed.>>INSPECTION END Trouble is not fixed.>>Replace three way catalyst assembly.
