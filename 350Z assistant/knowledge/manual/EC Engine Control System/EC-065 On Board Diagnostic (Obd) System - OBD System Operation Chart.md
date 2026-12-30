# [EC-65 to EC-70] ON BOARD DIAGNOSTIC (OBD) SYSTEM — OBD System Operation Chart — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-65 to EC-70 (EC.pdf pages 65–70), parts group 00028, Revision: 2006 November. Part 3 of 3 of the topic “ON BOARD DIAGNOSTIC (OBD) SYSTEM”.

In this file: OBD System Operation Chart (EC-65).

# [EC-65] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, 1ST TRIP DTC, DTC, AND DETECTABLE ITEMS — 2007 350Z service manual, Engine Control System

• When a malfunction is detected for the 1st time, the 1st trip DTC and the 1st trip freeze frame data are stored in the ECM memory.

# [EC-66] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, 1ST TRIP DTC, DTC, AND DETECTABLE ITEMS (continued) — 2007 350Z service manual, Engine Control System

• When the same malfunction is detected in two consecutive trips, the DTC and the freeze frame data are stored in the ECM memory, and the MIL will come on. For details, refer to EC-47, "Two Trip Detection Logic" .
• The MIL will go off after the vehicle is driven 3 times (driving pattern B) with no malfunction. The drive is counted only when the recorded driving pattern is met (as stored in the ECM). If another malfunction occurs while counting, the counter will reset.
• The DTC and the freeze frame data will be stored until the vehicle is driven 40 times (driving pattern A) without the same malfunction recurring (except for Misfire and Fuel Injection System). For Misfire and Fuel Injection System, the DTC and freeze frame data will be stored until the vehicle is driven 80 times (driving pattern C) without the same malfunction recurring. The “TIME” in “SELF-DIAGNOSTIC RESULTS” mode of CONSULT-III will count the number of times the vehicle is driven.
• The 1st trip DTC is not displayed when the self-diagnosis results in OK for the 2nd trip.

# [EC-66] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › SUMMARY CHART — 2007 350Z service manual, Engine Control System

| Items | Fuel Injection System | Misfire | Other |
|---|---|---|---|
| MIL (goes off) | 3 (pattern B) | 3 (pattern B) | 3 (pattern B) |
| DTC, Freeze Frame Data (no display) | 80 (pattern C) | 80 (pattern C) | 40 (pattern A) |
| 1st Trip DTC (clear) | 1 (pattern C), *¹ | 1 (pattern C), *¹ | 1 (pattern B) |
| 1st Trip Freeze Frame Data (clear) | *1, *2 | *1, *2 | 1 (pattern B) |

For details about patterns B and C under “Fuel Injection System” and “Misfire”, see EC-68 . For details about patterns A and B under “Other”, see EC-70 . *1: Clear timing is at the moment OK is detected. *2: Clear timing is when the same malfunction is detected in the 2nd trip.

# [EC-67] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, DTC, 1ST TRIP DTC AND DRIVING PATTERNS FOR “MISFIRE ” <EXHAUST QUALITY DETERIORATION>, “FUEL INJECTION SYSTEM” — 2007 350Z service manual, Engine Control System

[Figure SEF392S. Text in the figure: This driving pattern satisfies with B and C patterns.; This driving pattern; satisfies with C but not B.; NG; OK; Detection; satisfies with B but not C.; <Driving Pattern>; Vehicle; speed; 1st; 2nd; Trip; ON; IGN; OFF; MIL; lights up.; MIL lights up.; MIL goes off.; <MIL>; goes off.; Counter; DTC &; Freeze; NO DISPLAY; DISPLAY; <(1st trip) DTC & (1st trip) Freeze Frame Data>; Frame; Data; 1st trip; CLEAR; DTC.]
    *1: When the same malfunction is    *2: MIL will go off after vehicle is driven *3: When the same malfunction is
      detected in two consecutive trips,    3 times (pattern B) without any mal-    detected in two consecutive trips, the
      MIL will light up.    functions.    DTC and the freeze frame data will
be stored in ECM.
    *4: The DTC and the freeze frame data *5: When a malfunction is detected for *6: The 1st trip DTC and the 1st trip

# [EC-67] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, DTC, 1ST TRIP DTC AND DRIVING PATTERNS FOR “MISFIRE ” <EXHAUST QUALITY DETERIORATION>, “FUEL INJECTION SYSTEM” (continued) — 2007 350Z service manual, Engine Control System

will not be displayed any longer after    the 1st time, the 1st trip DTC and the    freeze frame data will be cleared at
      vehicle is driven 80 times (pattern C)    1st trip freeze frame data will be    the moment OK is detected.
      without the same malfunction. (The    stored in ECM.
      DTC and the freeze frame data still remain in ECM.)
    *7: When the same malfunction is    *8: 1st trip DTC will be cleared when
      detected in the 2nd trip, the 1st trip    vehicle is driven once (pattern C)
      freeze frame data will be cleared.    without the same malfunction after
          DTC is stored in ECM.

# [EC-68] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › EXPLANATION FOR DRIVING PATTERNS FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” › <Driving Pattern B> — 2007 350Z service manual, Engine Control System

Driving pattern B means the vehicle operation as follows: All components and systems should be monitored at least once by the OBD system.
• The B counter will be cleared when the malfunction is detected once regardless of the driving pattern.
• The B counter will be counted up when driving pattern B is satisfied without any malfunction.
• The MIL will go off when the B counter reaches 3. (*2 in OBD SYSTEM OPERATION CHART)

# [EC-68] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › EXPLANATION FOR DRIVING PATTERNS FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” › <Driving Pattern C> — 2007 350Z service manual, Engine Control System

Driving pattern C means the vehicle operation as follows: The following conditions should be satisfied at the same time: Engine speed: (Engine speed in the freeze frame data) ±375 rpm Calculated load value: (Calculated load value in the freeze frame data) x (1±0.1) [%] Engine coolant temperature (T) condition:
• When the freeze frame data shows lower than 70°C (158°F), T should be lower than 70°C (158°F).
• When the freeze frame data shows higher than or equal to 70°C (158°F), T should be higher than or equal to 70°C (158°F).

# [EC-68] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › EXPLANATION FOR DRIVING PATTERNS FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” › <Driving Pattern C> (continued) — 2007 350Z service manual, Engine Control System

Example: If the stored freeze frame data is as follows: Engine speed: 850 rpm, Calculated load value: 30%, Engine coolant temperature: 80°C (176°F) To be satisfied with driving pattern C, the vehicle should run under the following conditions: Engine speed: 475 - 1,225 rpm, Calculated load value: 27 - 33%, Engine coolant temperature: more than 70°C (158°F)
• The C counter will be cleared when the malfunction is detected regardless of vehicle conditions above.
• The C counter will be counted up when vehicle conditions above is satisfied without the same malfunction.
• The DTC will not be displayed after C counter reaches 80.(*2 in OBD SYSTEM OPERATION CHART)
• The 1st trip DTC will be cleared when C counter is counted once without the same malfunction after DTC is stored in ECM.

# [EC-69] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, DTC, 1ST TRIP DTC AND DRIVING PATTERNS EXCEPT  FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” — 2007 350Z service manual, Engine Control System

[Figure SEF393SD. Text in the figure: *1:; When the same malfunction is; *2:; MIL will go off after vehicle is driven; *3:; When the same malfunction is; This driving pattern satisfies with A and B patterns.; This driving pattern; satisfies with A but not B.; NG; OK; Detection; satisfies with B but not A.; Detection,; <Driving Pattern>; Vehicle; speed; Trip; 1st; 2nd; IGN; ON; OFF; MIL; lights up.; MIL lights up.; MIL goes off.; <MIL>; goes off.; Counter; DTC &; 'DISPLAY; NO DISPLAY; <(1st trip) DTC & (1st trip) Freeze Frame Data>; Freeze; NO DÍSPLAY; Frame; Data; DÍSPLAY; DISPLAY; 1st trip; CLEAR; CLÉAR; DTC; *1: When the same malfunction is;
[Figure SEF393SD, text continued: *2: MIL will go off after vehicle is driven; *3: When the same malfunction is.]

# [EC-69] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › RELATIONSHIP BETWEEN MIL, DTC, 1ST TRIP DTC AND DRIVING PATTERNS EXCEPT  FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” (continued) — 2007 350Z service manual, Engine Control System

detected in two consecutive trips,    3 times (pattern B) without any mal-    detected in two consecutive trips, the
      MIL will light up.    functions.    DTC and the freeze frame data will
be stored in ECM.
    *4: The DTC and the freeze frame data *5: When a malfunction is detected for *6: 1st trip DTC will be cleared after
      will not be displayed any longer after    the 1st time, the 1st trip DTC and the    vehicle is driven once (pattern B)
      vehicle is driven 40 times (pattern A)    1st trip freeze frame data will be    without the same malfunction.
      without the same malfunction.    stored in ECM.
      (The DTC and the freeze frame data still remain in ECM.)
    *7: When the same malfunction is
      detected in the 2nd trip, the 1st trip freeze frame data will be cleared.

# [EC-70] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › EXPLANATION FOR DRIVING PATTERNS EXCEPT  FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” › <Driving Pattern A> — 2007 350Z service manual, Engine Control System

[Figure AEC574. Text in the figure: Engine; °℃ (°F); coolant; temperature; - (1) Engine coolant temperature should go over 70°C (158°F).; 70 (158); 40 (104); 20 (68); (2) Engine coolant temperature should change more than 20°C; (68°F) after starting engine.; time; IGN ON; IGN OFF; speed; (3) Ignition switch should be changed from "ON" to "OFF".; rpm; - (4) Engine speed should go over 400 rpm.; 400.]
• The A counter will be cleared when the malfunction is detected regardless of (1) - (4).
• The A counter will be counted up when (1) - (4) are satisfied without the same malfunction.
• The DTC will not be displayed after the A counter reaches 40.(*2 in OBD SYSTEM OPERATION CHART)

# [EC-70] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD System Operation Chart › EXPLANATION FOR DRIVING PATTERNS EXCEPT  FOR “MISFIRE <EXHAUST QUALITY DETERIORATION>”, “FUEL INJECTION SYSTEM” › <Driving Pattern B> — 2007 350Z service manual, Engine Control System

Driving pattern B means the vehicle operation as follows: All components and systems should be monitored at least once by the OBD system.
• The B counter will be cleared when the malfunction is detected once regardless of the driving pattern.
• The B counter will be counted up when driving pattern B is satisfied without any malfunctions.
• The MIL will go off when the B counter reaches 3 (*2 in OBD SYSTEM OPERATION CHART).
