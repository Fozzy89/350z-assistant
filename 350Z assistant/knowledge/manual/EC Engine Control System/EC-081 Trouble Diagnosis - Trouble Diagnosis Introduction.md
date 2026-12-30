# [EC-81 to EC-86] TROUBLE DIAGNOSIS — Trouble Diagnosis Introduction — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-81 to EC-86 (EC.pdf pages 81–86), parts group 00004, Revision: 2006 November. Part 1 of 7 of the topic “TROUBLE DIAGNOSIS”.

In this file: Trouble Diagnosis Introduction (EC-81).

# [EC-81] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › INTRODUCTION — 2007 350Z service manual, Engine Control System

The engine has an ECM to control major systems such as fuel control, ignition control, idle air control system, etc. The ECM accepts input signals from sensors and instantly drives actuators. It is essential that both input and output signals are proper and stable. At the same time, it is important that there are no malfunctions such as vacuum leaks, fouled spark plugs, or other malfunctions with the engine.
[Figure MEF036D. Text in the figure: Sensors; Actuators; ECM.]
It is much more difficult to diagnose an incident that occurs intermittently rather than continuously. Most intermittent incidents are caused by poor electric connections or improper wiring. In this case, careful checking of suspected circuits may help prevent the replacement of good parts.
[Figure SEF233G. Text in the figure: INFO.; CAUSE.]

# [EC-81] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › INTRODUCTION (continued) — 2007 350Z service manual, Engine Control System

A visual check only may not find the cause of the incidents. A road test with CONSULT-III (or GST) or a circuit tester connected should be performed. Follow the WORK FLOW on EC-82 . Before undertaking actual checks, take a few minutes to talk with a customer who approaches with a driveability complaint. The customer can supply good information about such incidents, especially intermittent ones. Find out what symptoms are present and under what conditions they occur. A DIAGNOSTIC WORKSHEET like the example on EC-86  should be used. Start your diagnosis by looking for conventional malfunctions first. This will help troubleshoot driveability malfunctions on an electronically controlled engine vehicle.
[Figure SEF234G.]

# [EC-82] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Overall Sequence — 2007 350Z service manual, Engine Control System

[Figure PBIB3456E. Text in the figure: Inspection start; 1. Get information for symptom; Get the detailed information about symptom from the; customer.; 2. Check DTC*1; Check DTC*1.; Print out DTC*1 and freeze frame data*2; (or, write it down).; Check related service bulletins.; Symptom is described.; Symptom is not described.; DTC*1 is detected.; DTC*1 is not detected.; 3. Confirm the symptom; 4. Confirm the symptom; Try to confirm the symptom described by the; 5. Perform DTC Confirmation Procedure; 6. Perform Basic Inspection; With CONSULT-III; Without CONSULT-III; 9. Detect malfunctioning; 7. Perform “SPEC” in “DATA MONITOR”; system by Symptom; Within the; mode; SP value; Matrix Chart; Out of the SP value; 8. Detect malfunctioning part by; TROUBLE DIAGNOSIS; Malfunctioning part; - SPECIFICATION VALUE; is not detected.; 10. Detect malfunctioning part by; is detected.; Diagnostic Procedure; 11.

# [EC-82] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Overall Sequence (continued) — 2007 350Z service manual, Engine Control System

Repair or replace the malfunctioning part; NG; 12. Final check; (DTC*1 is detected.); Make sure that the symptom is not detected.; (Symptom remains.); Perform DTC Confirmation Procedure again, and then; make sure that the malfunction can be repaired securely.; OK;
[Figure PBIB3456E, text continued: INSPECTION END; *1: Include 1st trip DTC.; *2: Include 1st trip freeze frame data..]

# [EC-83] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 1. GET INFORMATION FOR SYMPTOM — 2007 350Z service manual, Engine Control System

Get the detailed information from the customer about the symptom (the condition and the environment when the incident/malfunction occurred) using the EC-85, "DIAGNOSTIC WORKSHEET" .
        >> GO TO 2.

# [EC-83] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 2. CHECK DTC*¹ — 2007 350Z service manual, Engine Control System

1. Check DTC*¹ .
2. Perform the following procedure if DTC*¹  is displayed.
– Record DTC*¹  and freeze frame data*² . (Print them out with CONSULT-III or GST.)
– Erase DTC*¹ . (Refer to EC-61, "HOW TO ERASE EMISSION-RELATED DIAGNOSTIC INFORMATION" .)
– Study the relationship between the cause detected by DTC*¹  and the symptom described by the customer. (Symptom Matrix Chart is useful. Refer to EC-90, "Symptom Matrix Chart" .)
3. Check related service bulletins for information.
Is any symptom described and any DTC detected?
  Symptom is described, DTC*¹  is displayed>>GO TO 3. Symptom is described, DTC*¹  is not displayed>>GO TO 4. Symptom is not described, DTC*¹  is displayed>>GO TO 5.

# [EC-83] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 3. CONFIRM THE SYMPTOM — 2007 350Z service manual, Engine Control System

Try to confirm the symptom described by the customer (except MIL ON). DIAGNOSIS WORK SHEET is useful to verify the incident. Connect CONSULT-III to the vehicle and check diagnosis results. Verify relation between the symptom and the condition when the symptom is detected.
        >> GO TO 5.

# [EC-83] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 4. CONFIRM THE SYMPTOM — 2007 350Z service manual, Engine Control System

Try to confirm the symptom described by the customer. DIAGNOSIS WORK SHEET is useful to verify the incident. Connect CONSULT-III to the vehicle and check diagnosis results. Verify relation between the symptom and the condition when the symptom is detected.
        >> GO TO 6.

# [EC-84] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 5. PERFORM DTC CONFIRMATION PROCEDURE — 2007 350Z service manual, Engine Control System

Perform DTC Confirmation Procedure for the displayed DTC*¹ , and then make sure that DTC*¹  is detected again. If two or more DTCs*¹  are detected, refer to EC-87, "DTC Inspection Priority Chart"  and determine trouble diagnosis order.
**NOTE:**
• Freeze frame data*²  is useful if the DTC*¹  is not detected.
• Perform Overall Function Check if DTC Confirmation Procedure is not included on Service Manual. This simplified check procedure is an effective alternative though DTC*¹  cannot be detected during this check. If the result of Overall Function Check is NG, it is the same as the detection of DTC*¹  by DTC Confirmation Procedure.
Is DTC*¹  detected?
  Yes    >> GO TO 10.
  No    >> Check according to EC-141, "TROUBLE DIAGNOSIS FOR INTERMITTENT INCIDENT" .

# [EC-84] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 6. PERFORM BASIC INSPECTION — 2007 350Z service manual, Engine Control System

Perform EC-71, "Basic Inspection" .
  With CONSULT-III>>GO TO 7. Without CONSULT-III>>GO TO 9.

# [EC-84] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 7. PERFORM SPEC IN DATA MONITOR MODE — 2007 350Z service manual, Engine Control System

With CONSULT-III
Make sure that “MAS A/F SE-B1”, “MAS A/F SE-B2”, “B/FUEL SCHDL”, and “A/F ALPHA-B1”, “A/F ALPHA- B2” are within the SP value using CONSULT-III “SPEC” in "DATA MONITOR" mode. Refer to EC-133, "Diagnostic Procedure" . Are they within the SP value?
  Yes    >> GO TO 9.
  No    >> GO TO 8.

# [EC-84] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 8. DETECT MALFUNCTIONING PART BY TROUBLE DIAGNOSIS - SPECIFICATION VALUE — 2007 350Z service manual, Engine Control System

Detect malfunctioning part according to EC-132, "TROUBLE DIAGNOSIS - SPECIFICATION VALUE" . Is malfunctioning part detected?
  Yes    >> GO TO 11.
  No    >> GO TO 9.

# [EC-84] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 9. DETECT MALFUNCTIONING SYSTEM BY SYMPTOM MATRIX CHART — 2007 350Z service manual, Engine Control System

Detect malfunctioning system according to EC-90, "Symptom Matrix Chart"  based on the confirmed symptom in step 4, and determine the trouble diagnosis order based on possible causes and symptom.
        >> GO TO 10.

# [EC-85] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 10. DETECT MALFUNCTIONING PART BY DIAGNOSTIC PROCEDURE — 2007 350Z service manual, Engine Control System

Inspect according to Diagnostic Procedure of the system.
**NOTE:**
The Diagnostic Procedure in EC section described based on open circuit inspection. A short circuit inspection is also required for the circuit check in the Diagnostic Procedure. For details, refer to Circuit Inspection in GI-27, "How to Perform Efficient Diagnosis for an Electrical Incident" . Is malfunctioning part detected?
  Yes    >> GO TO 11.
  No    >> Monitor input data from related sensors or check voltage of related ECM terminals using CON-
          SULT-III. Refer to EC-127, "CONSULT-III Reference Value in Data Monitor" , EC-103, "ECM Terminals and Reference Value" .

# [EC-85] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 11. REPAIR OR REPLACE THE MALFUNCTIONING PART — 2007 350Z service manual, Engine Control System

1. Repair or replace the malfunctioning part.
2. Reconnect parts or connectors disconnected during Diagnostic Procedure again after repair and replacement.
3. Check DTC. If DTC is displayed, erase it, refer to EC-61, "HOW TO ERASE EMISSION-RELATED DIAG- NOSTIC INFORMATION" .
        >> GO TO 12.

# [EC-85] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › WORK FLOW › Detailed Flow › 12. FINAL CHECK — 2007 350Z service manual, Engine Control System

When DTC was detected in step 2, perform DTC Confirmation Procedure or Overall Function Check again, and then make sure that the malfunction have been repaired securely. When symptom was described from the customer, refer to confirmed symptom in step 3 or 4, and make sure that the symptom is not detected. OK or NG
  NG (DTC*¹  is detected)>>GO TO 10. NG (Symptom remains)>>GO TO 6.
  OK    >> 1. Before returning the vehicle to the customer, make sure to erase unnecessary DTC*¹  in ECM
          and TCM (Transmission Control Module). (Refer to EC-61, "HOW TO ERASE EMISSION- RELATED DIAGNOSTIC INFORMATION"  and AT-38, "HOW TO ERASE DTC" .)
          2. If the completion of SRT is needed, drive vehicle under the specific driving pattern. Refer to EC-
          58, "Driving Pattern" .
          3. INSPECTION END
*1: Include 1st trip DTC. *2: Include 1st trip freeze frame data.

# [EC-85] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › DIAGNOSTIC WORKSHEET › Description — 2007 350Z service manual, Engine Control System

There are many operating conditions that lead to the malfunction of engine components. A good grasp of such conditions can make troubleshooting faster and more accurate. In general, each customer feels differently about a incident. It is important to fully understand the symptoms or conditions for a customer complaint. Utilize a diagnostic worksheet like the one on the next page in order to organize all the information for troubleshooting. Some conditions may cause the MIL to come on steady or blink and DTC to be detected. Examples:
[Figure SEF907L. Text in the figure: KEY POINTS; WHAT; Vehicle & engine model; Date, Frequencies; WHEN; WHERE..... Road conditions; HOW; Operating conditions,; Weather conditions,; Symptoms.]
• Vehicle ran out of fuel, which caused the engine to misfire.
• Fuel filler cap was left off or incorrectly screwed on, allowing fuel to evaporate into the atmosphere.

# [EC-86] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › DIAGNOSTIC WORKSHEET › Worksheet Sample — 2007 350Z service manual, Engine Control System

[Figure MTBL0017. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Customer name MR/MS; Model & Year; VIN; Engine #; Trans.; Mileage; Incident Date; Manuf. Date; In Service Date; Vehicle ran out of fuel causing misfire; Fuel and fuel filler cap; Fuel filler cap was left off or incorrectly screwed on.; ] Impossible to start; ] No combustion; Partial combustion; ] Startability; Partial combustion affected by throttle position; Partial combustion NOT affected by throttle position; Possible but hard to start; ] Others [; Unstable; High idle; ]Idling; No fast idle; Low idle; Symptoms; Others [; Stumble; Surge; 1 Knock; Lack of power; ] Driveability; Intake backfire; Exhaust backfire; At the time of start; While idling; Engine stall; While accelerating; While decelerating; Just after stopping; While loading; Recently; Incident occurrence; Just after delivery; In the morning;

# [EC-86] TROUBLE DIAGNOSIS › Trouble Diagnosis Introduction › DIAGNOSTIC WORKSHEET › Worksheet Sample (continued) — 2007 350Z service manual, Engine Control System

[Figure MTBL0017, text continued: At night; □ In the daytime; Frequency; All the time; Under certain conditions; Sometimes; Weather conditions; Not affected; Weather; Fine; Raining; Snowing; Temperature; Hot; Warm; Cool; Cold; Humid; During warm-up; After warm-up; Engine conditions; Engine speed; 2,000; 4,000; 6,000; 8,000 rpm; Road conditions; In town; ] In suburbs; Highway; Off road (up/down); At starting; ] While idling; □At racing; 1 While cruising; Driving conditions; ] While turning (RH/LH); Vehicle speed; 60 MPH; Malfunction indicator lamp; Turned on; Not turned on.]
