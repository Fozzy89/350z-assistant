# [STC-4 to STC-10] TROUBLE DIAGNOSIS — 2007 350Z service manual, Steering Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section STC (Steering Control System), STC-4 to STC-10 (STC.pdf pages 4–10), parts group 00004, Revision: 2006 November.

In this file: How to Perform Trouble Diagnosis (STC-4); Component Parts Location (STC-4); Wiring Diagram — EPS — (STC-5); Control Unit Input/Output Signal Standard (STC-6); For Fast and Accurate Trouble Diagnosis (STC-7); Basic Inspection (STC-7); Inspection: Power Steering Control Unit Power Supply Circuit and Ground (STC-7); Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed (STC-8).

# [STC-4] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis › BASIC CONCEPT — 2007 350Z service manual, Steering Control System

• The most important point to perform trouble diagnosis is to understand systems (control and mechanism) in vehicle thoroughly.
• It is also important to clarify customer complaints before inspection. First of all, reproduce symptom, and understand it fully. Ask customer about his/her complaints carefully. In some cases, they will be necessary to check symptom by driving vehicle with customer.
[Figure SEF234G.]
    **CAUTION:**
    **Customers are not professionals. Do not assume “maybe customer means...” or “maybe customer mentioned this symptom”.**

# [STC-4] TROUBLE DIAGNOSIS › How to Perform Trouble Diagnosis › BASIC CONCEPT (continued) — 2007 350Z service manual, Steering Control System

• It is essential to check symptoms right from beginning in order to repair a malfunction completely. For an intermittent malfunction, it is important to reproduce symptom based on interview with customer and past examples. Do not perform inspection on ad hoc basis. Most intermittent malfunctions are caused by poor contacts. In this case, it will be effective to shake suspected harness or connector by hand. When repairs are performed without any symptom check, no one can judge if malfunction has actually been eliminated.
[Figure SEF233G. Text in the figure: INFO.; CAUSE.]
• Always read “GI General Information” to confirm general precautions. Refer to GI-3, "General Precautions" .

# [STC-4] TROUBLE DIAGNOSIS › Component Parts Location — 2007 350Z service manual, Steering Control System

[Figure SGIA1708E.]
  1. Power steering control unit    2. Power steering solenoid valve

# [STC-5] TROUBLE DIAGNOSIS [EPS] › Wiring Diagram — EPS — — 2007 350Z service manual, Steering Control System

[Wiring diagram TGWT0084E. Text read from the wiring diagram (labels only, connections are in the drawing): STC-EPS-01; IGNITION SWITCH; ON OR START; IPDM E/R; (INTELLIGENT; 10A; POWER; DISTRIBUTION; REFER TO PG-POWER.; :DATA LINE; 82; MODULE; ENGINE ROOM); 43; E8; G/R; UNIFIED METER; AND A/C AMP.; M48; , M49; 2P/R; CAN-H; CAN-L; 34; 11; 73G; E108; M15; G/B; TO LAN-CAN; VIGN; VSP; POWER STEERING; CONTROL UNIT; SOL; M68; TACHO; GND; 10; LG; 19H; M72; 18H; F102; B/R;

# [STC-5] TROUBLE DIAGNOSIS [EPS] › Wiring Diagram — EPS — (continued) — 2007 350Z service manual, Steering Control System

[Wiring diagram TGWT0084E, text continued: STEERING; SOLENOID; VALVE; F43; 110; ECM; M71; M66; M30; REFER TO THE FOLLOWING.; JUNCTION (SMJ); -SUPER MULTIPLE; 1112; 13; 14; 15; 16; 17; 18; 19; 20; 21; 29; 30; 22; 31; 23; 24; 32; 33; 25; 26; 27; 35; 28; 36; M49; GY; H.S.; -ELECTRICAL UNITS; 37; 12; 44; 42; 41;
[Wiring diagram TGWT0084E, text continued: 40; 39; 38.]

# [STC-6] TROUBLE DIAGNOSIS [EPS] › Control Unit Input/Output Signal Standard › STANDARD BY CIRCUIT TESTER AND OSCILLOSCOPE — 2007 350Z service manual, Steering Control System

**CAUTION:**
**When checked using a circuit tester for voltage measurement, connector terminals should not be forcefully extended.**

| Terminal |  | Measuring point | Measuring condition |  | Standard |
|---|---|---|---|---|---|
| + (wire color) | – | Measuring point | Measuring condition |  | Standard |
| 1 (LG) | Ground | Power steering solenoid valve | Normal (Vehicle speed) | 0 km/h (0 MPH) | Approx. 4.4 - 6.6 V |
| 1 (LG) | Ground | Power steering solenoid valve | Normal (Vehicle speed) | 100 km/h (62 MPH) | Approx. 2.4 - 3.6 V |
| 1 (LG) | Ground | Power steering solenoid valve | In fail-safe mode (Engine speed) | 0 - 1,500 rpm | Approx. 4.4 - 6.6 V |
| 1 (LG) | Ground | Power steering solenoid valve | In fail-safe mode (Engine speed) | 1,500 - 3,000 rpm | Approx. 3.5 V |

# [STC-6] TROUBLE DIAGNOSIS [EPS] › Control Unit Input/Output Signal Standard › STANDARD BY CIRCUIT TESTER AND OSCILLOSCOPE (continued) — 2007 350Z service manual, Steering Control System

(table continued)

| Terminal |  | Measuring point | Measuring condition |  | Standard |
|---|---|---|---|---|---|
| 1 (LG) | Ground | Power steering solenoid valve | In fail-safe mode (Engine speed) | More than 3,000 rpm | Approx. 2.1 V |
| 3 (G/B) | Ground | IGN | Ignition switch ON. |  | Battery voltage (Approx. 12 V) |
| 5 (B) | Ground | Solenoid ground | Always |  | Approx. 0 V |
| 6 (B) | Ground | Ground | Always |  | Approx. 0 V |
| 8 (L) | Ground | Vehicle speed signal (2-pulse) | At 40 km/h (25MPH) | At 40 km/h (25MPH) | [Figure ELF1080D] |
| 10 (Y) | Ground | Engine speed signal | At idle after warming up |  | [Figure PBIA3654J] |
| 10 (Y) | Ground | Engine speed signal | At approx. 2,000 rpm | At approx. 2,000 rpm | [Figure PBIA3655J] |

# [STC-6] TROUBLE DIAGNOSIS [EPS] › Control Unit Input/Output Signal Standard › STANDARD BY CIRCUIT TESTER AND OSCILLOSCOPE (continued) — 2007 350Z service manual, Steering Control System

[Figure ELF1080D. Text in the figure: (V); 642; -50ms.]
[Figure PBIA3654J. Text in the figure: (V); 20ms.]
[Figure PBIA3655J. Text in the figure: (V); 20ms.]

# [STC-7] TROUBLE DIAGNOSIS [EPS] › For Fast and Accurate Trouble Diagnosis — 2007 350Z service manual, Steering Control System

Check the following items with the vehicle stopped
• Is air pressure and size of tires proper?
• Is the specified part used for the steering wheel?
• Is control unit a genuine part?
• Are there any fluid leakage from steering gear assembly, power steering oil pump, and hydraulic pipes, etc? Refer to PS-6, "POWER STEERING FLUID" .
• Is the fluid level proper? Refer to PS-6, "POWER STEERING FLUID" .
• Is the wheel alignment adjusted properly? Refer to FSU-6, "Wheel Alignment Inspection" .
• Are there any damage or modification to suspension or body resulting in increased weight or altered ground clearance?
• Check each link installation condition of suspension and axle.
• Check each connector connection condition.
Check the following items while driving the vehicle
• Check conditions when the malfunction occurred (5W 1H).
• Is the engine condition normal?

# [STC-7] TROUBLE DIAGNOSIS [EPS] › Basic Inspection › POWER SUPPLY CIRCUIT TERMINAL LOOSENESS AND BATTERY — 2007 350Z service manual, Steering Control System

Check battery terminals for looseness on both positive and negative ones and ground connection. Also make sure that battery voltage does not drop.

# [STC-7] TROUBLE DIAGNOSIS [EPS] › Inspection: Power Steering Control Unit Power Supply Circuit and Ground › 1. CHECK POWER STEERING CONTROL UNIT CONNECTOR — 2007 350Z service manual, Steering Control System

Turn ignition switch OFF, disconnect power steering control unit harness connector, and check terminal for deformation, disconnection, looseness, etc. OK or NG
  OK    >> GO TO 2.
  NG    >> Connector terminal connection is loose, damaged, open, or shorted. Repair or replace the termi-
          nal.

# [STC-7] TROUBLE DIAGNOSIS [EPS] › Inspection: Power Steering Control Unit Power Supply Circuit and Ground › 2. CHECK POWER STEERING CONTROL UNIT GROUND CIRCUIT — 2007 350Z service manual, Steering Control System

Disconnect power steering control unit harness connector M68, and then check continuity between power steering control unit harness connector M68 terminal 6 and ground.
[Figure SGIA1709E. Text in the figure: H.S.; Power steering control; unit harness connector.]
        **Terminal 6 – Ground : Continuity exist.**
OK or NG
  OK    >> GO TO 3.
  NG    >> Ground circuit open or shorted. Repair or replace any
          inoperative parts.

# [STC-8] TROUBLE DIAGNOSIS [EPS] › Inspection: Power Steering Control Unit Power Supply Circuit and Ground › 3. CHECK POWER STEERING CONTROL UNIT POWER SUPPLY CIRCUIT — 2007 350Z service manual, Steering Control System

Turn ignition switch ON, and then check voltage between power steering control unit harness connector M68 and ground.
[Figure SGIA1710E. Text in the figure: CM; T.S.; Power steering control; unit harness connector.]
        **Terminal 3 – ground : Battery voltage (Approx. 12 V)**
OK or NG
  OK    >> Power supply and ground circuit are normal.
  NG    >> Power supply circuit open or shorted. Repair or replace
          any inoperative parts.

# [STC-8] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed — 2007 350Z service manual, Steering Control System

Heavy steering force with the static steering/light steering force during high-speed driving

# [STC-8] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 1. POWER STEERING SOLENOID VALVE SIGNAL INSPECTION 1 — 2007 350Z service manual, Steering Control System

1. Start engine.
2. Change the vehicle speed from 0 to 100 km/h (0 to 62 MPH) slowly, and then check voltage between power steering control unit harness connector M68 and ground.
[Figure SGIA1711E. Text in the figure: H.S.; Power steering control; unit harness connector.]
        **Terminal 1 – ground : The voltage has changed from**
          **approximately 4.4 - 6.6 V to approximately 2.4 - 3.6 V**
OK or NG
  OK    >> GO TO 2.
  NG    >> GO TO 7.

# [STC-8] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 2. POWER STEERING SOLENOID VALVE SIGNAL INSPECTION 2 — 2007 350Z service manual, Steering Control System

1. Activate fail-safe function by running the engine speed at 1,500 rpm or higher for 10 seconds with the vehicle stopped.
2. Change the engine speed to the idling, to approximately 1,600 rpm, and to approximately 3,000 rpm slowly, and then check voltage between power steering control unit harness connector M68 and ground.
[Figure SGIA1711E. Text in the figure: H.S.; Power steering control; unit harness connector.]
        **Terminal 1 – ground : The voltage has changed from**
          **approximately 5.5 V to approximately 2.1 V step-by-step.**
OK or NG
  OK    >> GO TO 3.
  NG    >> GO TO 8.

# [STC-8] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 3. CHECK POWER STEERING SOLENOID VALVE CONNECTOR — 2007 350Z service manual, Steering Control System

Turn ignition switch OFF, disconnect power steering solenoid valve harness connector, and check terminal for deformation, disconnection, looseness, etc. OK or NG
  OK    >> GO TO 4.
  NG    >> Harness or connector open or shorted. Repair or replace any inoperative parts.

# [STC-9] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 4. CHECK POWER STEERING SOLENOID VALVE POWER SUPPLY CIRCUIT — 2007 350Z service manual, Steering Control System

Check continuity between power steering control unit harness connector M68 and power steering solenoid valve harness connector F43.
[Figure SGIA1712E. Text in the figure: COFF; T.S.; Power steering solenoid; valve harness connector; Power steering control; unit harness connector.]

| Power steering control unit | Power steering solenoid valve | Continuity |
|---|---|---|
| Terminal 1 | Terminal 1 | Yes |

OK or NG
  OK    >> GO TO 5.
  NG    >> Open or short in harness. Repair or replace any inoper-
          ative parts.

# [STC-9] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 5. CHECK POWER STEERING SOLENOID VALVE GROUND CIRCUIT — 2007 350Z service manual, Steering Control System

Check continuity between power steering control unit harness connector M68 and power steering solenoid valve harness connector F43.
[Figure SGIA1729E. Text in the figure: T.S.; Power steering control; unit harness connector; Power steering solenoid; valve harness connector.]

| Power steering control unit | Power steering solenoid valve | Continuity |
|---|---|---|
| Terminal 5 | Terminal 2 | Yes |

OK or NG
  OK    >> GO TO 6.
  NG    >> Open or short in harness. Repair or replace any inoper-
          ative parts.

# [STC-9] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 6. CHECK POWER STEERING SOLENOID VALVE — 2007 350Z service manual, Steering Control System

Apply voltage power steering solenoid valve connector, and then make sure that the operating sound (clicking sound) is heard.
[Figure SGIA1731E. Text in the figure: E#C; T.S.; Power steering solenoid; valve harness connector; BAT.]
        **Terminal 1 (+) - 2 (–) : Operating sound is heard.**
OK or NG
  OK    >> Perform steering turning torque inspection. Refer to PS-
          7, "CHECKING STEERING WHEEL TURNING FORCE" .
  NG    >> Power steering solenoid valve is inoperative. Replace.

# [STC-10] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 7. CHECK VEHICLE SPEED SIGNAL CIRCUIT — 2007 350Z service manual, Steering Control System

Change the vehicle speed, and then check voltage waveform between power steering control unit harness connector M68 and ground.
[Figure SGIA1713E. Text in the figure: H.S.; Power steering control; unit harness connector.]
          Repeat Approx. 0 V and approx. 5 V
[Figure ELF1080D. Text in the figure: (V); 642; -50ms.]
  Terminal 8 – Ground
OK or NG
  OK    >> Power steering control unit is inoperative. Replace.
  NG    >> Check the following systems and replace if necessary.
          • Harness between unified meter & A/C amp and power steering control unit.
          • Unified meter & A/C amp and vehicle speed signal circuit Refer to DI-44, "UNIFIED METER AND A/C AMP" .

# [STC-10] TROUBLE DIAGNOSIS [EPS] › Symptom: The Steering Force Does Not Change Smoothly According to the Vehicle Speed › 8. CHECK ENGINE SPEED SIGNAL CIRCUIT — 2007 350Z service manual, Steering Control System

Warm up the engine, and then check voltage waveform between power steering control unit harness connector M68 and ground when the engine speed is the idling and at approximately 2,000 rpm.
[Figure SGIA1714E. Text in the figure: H.S.; Power steering control; unit harness connector.]

| Terminal 10 – Ground | [Figure PBIA3654J] At Idle |
|---|---|
| Terminal 10 – Ground | [Figure PBIA3655J] Approx. 2,000 rpm |

[Figure PBIA3654J. Text in the figure: (V); 20ms.]
[Figure PBIA3655J. Text in the figure: (V); 20ms.]
OK or NG
  OK    >> Power steering control unit is inoperating. Replace it.
  NG    >> Check the following systems and replace if malfunction is detected.
          • Harness between ECM and power steering control unit
          • ECM engine speed signal circuit. Refer to EC-116, "CONSULT-III Function (ENGINE)" .
