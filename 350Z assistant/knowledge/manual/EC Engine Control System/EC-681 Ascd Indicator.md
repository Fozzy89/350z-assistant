# [EC-681 to EC-683] ASCD INDICATOR — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-681 to EC-683 (EC.pdf pages 681–683), parts group 24814, Revision: 2006 November.

In this file: Component Description (EC-681); CONSULT-III Reference Value in Data Monitor Mode (EC-681); Wiring Diagram (EC-682); Diagnostic Procedure (EC-683).

# [EC-681] ASCD INDICATOR › Component Description — 2007 350Z service manual, Engine Control System

ASCD indicator lamp illuminates to indicate ASCD operation status. Lamp has two indicators, CRUISE, SET, and is integrated in combination meter. CRUISE indicator illuminates when MAIN switch on ASCD steering switch is turned ON to indicated that ASCD system is ready for operation. SET indicator illuminates when following conditions are met.
• CRUISE indicator is illuminated.
• SET/COAST switch on ASCD steering switch is turned ON while vehicle speed is within the range of ASCD setting.
SET indicator remains lit during ASCD control. Refer to EC-30, "AUTOMATIC SPEED CONTROL DEVICE (ASCD)"  for the ASCD function.

# [EC-681] ASCD INDICATOR › CONSULT-III Reference Value in Data Monitor Mode — 2007 350Z service manual, Engine Control System

Specification data are reference value.

| MONITOR ITEM | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| CRUISE LAMP | • Ignition switch: ON | MAIN switch: Pressed at the 1st time → at the 2nd time | ON → OFF |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89MPH) | ASCD: Operating | ON |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89MPH) | ASCD: Not operating | OFF |

# [EC-682] ASCD INDICATOR › Wiring Diagram — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1677E. Text read from the wiring diagram (labels only, connections are in the drawing): EC-ASCIND-01; BATTERY; IGNITION SWITCH; ON OR START; FUSE BLOCK; : DETECTABLE LINE FOR DTC; 10A; (J/B); REFER TO PG-POWER.; : NON-DETECTABLE LINE FOR DTC; 19; 14; M4; :DATA LINE; 8A; 5A; R/W; G/Y; 24; 23; SET; CRUISE; METER; COMBINATION; UNIFIED METER CONTROL UNIT; M19; 22; 21; 10; 11; 12; L/OR; R/G; TX; RX; (COMB; UNIFIED METER; METER); AND A/C AMP.; M48; CAN-H; CAN-L; TO LAN-CAN; 114; 113;

# [EC-682] ASCD INDICATOR › Wiring Diagram (continued) — 2007 350Z service manual, Engine Control System

[Wiring diagram TBWT1677E, text continued: M30; M66; ECM; M71; REFER TO THE FOLLOWING.; 121110; -FUSE BLOCK-JUNCTION; 242322; 20; 18; 17; 16; 15; 13; 1112; GY; H.S.; BOX (J/B); 97101 105; 109; 117; 121; 125; 98; 102; 106; 110; 118; 122; 126; 99; 103; 107; 111; 115; 119; 123; 127; 100104 108 112 116; 120; 124; 128.]

# [EC-683] ASCD INDICATOR › Diagnostic Procedure › 1. CHECK OVERALL FUNCTION — 2007 350Z service manual, Engine Control System

Check ASCD indicator under the following conditions.

| ASCD INDICATOR | CONDITION |  | SPECIFICATION |
|---|---|---|---|
| CRUISE LAMP | • Ignition switch: ON | • MAIN switch: Pressed at the 1st time → at the 2nd time | ON → OFF |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89 MPH) | ASCD: Operating | ON |
| SET LAMP | • MAIN switch: ON • When vehicle speed is between 40 km/h (25 MPH) and 144 km/h (89 MPH) | ASCD: Not operating | OFF |

OK or NG
  **OK    >> INSPECTION END**
  NG    >> GO TO 2.

# [EC-683] ASCD INDICATOR › Diagnostic Procedure › 2. CHECK DTC — 2007 350Z service manual, Engine Control System

Check that DTC U1000 or U1001 is not displayed. OK or NG
  OK    >> GO TO 3.
  NG    >> Perform trouble diagnoses for DTC U1000, U1001. Refer to EC-151, "DTC U1000, U1001 CAN
          COMMUNICATION LINE" .

# [EC-683] ASCD INDICATOR › Diagnostic Procedure › 3. CHECK DTC WITH “UNIFIED METER AND A/C AMP.” — 2007 350Z service manual, Engine Control System

Refer to DI-47, "SELF-DIAGNOSTIC RESULTS" . OK or NG
  OK    >> GO TO 4.
  NG    >> Go to DI-52, "DTC [B2202] Meter Communication Circuit" .

# [EC-683] ASCD INDICATOR › Diagnostic Procedure › 4. CHECK INTERMITTENT INCIDENT — 2007 350Z service manual, Engine Control System

Refer to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .
        **>> INSPECTION END**
