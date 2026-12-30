# [BRC-61 to BRC-67] TROUBLE DIAGNOSIS FOR SYSTEM — Wheel Sensor System — 2007 350Z service manual, Brake Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section BRC (Brake Control System), BRC-61 to BRC-67 (BRC.pdf pages 61–67), parts group 00000, Revision: 2006 November. Part 1 of 2 of the topic “TROUBLE DIAGNOSIS FOR SYSTEM”.

In this file: Wheel Sensor System (BRC-61); Engine System (BRC-63); ABS Actuator and Electric Unit (Control Unit) (BRC-63); ABS Actuator and Electric Unit (Control Unit) Power and Ground Systems (BRC-64); ABS Actuator Relay or ABS Motor Relay Power System (BRC-65); Stop Lamp Switch System (BRC-66).

# [BRC-61] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System — 2007 350Z service manual, Brake Control System

After using the CONSULT-III SELF-DIAG RESULTS to determine the location of the malfunctioning wheel sensor, check all areas to determine the component to be replaced.
**CAUTION:**
• Do not measure the resistance value and also voltage between the sensor terminal with tester etc., because the sensor is an active sensor.
• Do not expand the terminal of the connector with a/the tester terminal stick, when it does the inspection with the tester.

# [BRC-61] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          FR RH SENSOR -1, -2
          FR LH SENSOR -1, -2
          RR RH SENSOR -1, -2
          RR LH SENSOR -1, -2
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-61] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 2. CHECK TIRE — 2007 350Z service manual, Brake Control System

Check air pressure, wear, and size. Are the air pressure, wear, and size within the standard values?
  YES    >> GO TO 3.
  NO    >> Adjust air pressure, or replace tire.

# [BRC-61] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 3. CHECK SENSOR AND SENSOR ROTOR — 2007 350Z service manual, Brake Control System

• Check the condition of the sensor mount (for looseness, etc.).
• Check the surface of the front sensor rotor rubber for damage.
• Check the rear sensor rotor for damage.
OK or NG
  OK    >> GO TO 4.
  NG    >> Repair wheel sensor mount or replace the sensor rotor.

# [BRC-61] TROUBLE DIAGNOSIS FOR SYSTEM › Wheel Sensor System › INSPECTION PROCEDURE › 4. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector and malfunctioning wheel sensor connector E42 (FR - LH) or E27 (FR - RH) or T5 (RR - RH, LH). Check the terminal to see if it is deformed, disconnected, loose, etc., and replace it if any non-standard condition is found.
2. Reconnect connector, drive at a speed of approximately 30 km/h (19 MPH) or more for approximately 1 minute, and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 5.

# [BRC-62] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 5. CHECK WHEEL SENSOR HARNESS — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect wheel sensor connector E42 (FR - LH) or E27 (FR - RH) or T5 (RR - RH, LH) and ABS actuator and electric unit (control unit) connector E51.
[Figure SFIA3245E. Text in the figure: Wheel sensor; harness side; T.S.; connector; Front RH,LH; ABS actuator and electric unit; (control unit) harness side; 7,9,11,13,16,22,24,26,28,30; Rear.]
2. Check continuity between terminals. (Also check the continuity when the steering wheel is turned right and left and when the sensor harness inside the wheel well is moved.)

# [BRC-62] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 5. CHECK WHEEL SENSOR HARNESS (continued) — 2007 350Z service manual, Brake Control System

|  | Power system |  | Signal system |  | Ground system |  |
|---|---|---|---|---|---|---|
| Wheel | ABS actuator and electric unit (control unit) | Wheel sensor | ABS actuator and electric unit (control unit) | Wheel sensor | ABS actuator and electric unit (control unit) (signal) | ABS actuator and electric unit (control unit) (ground) |
| Front RH | 24 | 1 | 9 | 2 | 24, 9 | 16, 30 |
| Front LH | 22 | 1 | 7 | 2 | 22, 7 | 16, 30 |
| Rear RH | 28 | 1 | 13 | 2 | 28, 13 | 16, 30 |
| Rear LH | 26 | 3 | 11 | 4 | 26, 11 | 16, 30 |

        **Power system    : Continuity should exist.**
        **Signal system    : Continuity should exist.**
        **Ground system    : Continuity should not exist.**
OK or NG
  OK    >> GO TO 6.
  NG    >> Repair or replace harness and connector that have malfunction.

# [BRC-62] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Wheel Sensor System › INSPECTION PROCEDURE › 6. CHECK WHEEL SENSOR POWER SUPPLY CIRCUIT — 2007 350Z service manual, Brake Control System

1. Disconnect malfunctioning wheel sensor connector.
[Figure SFIA3399E. Text in the figure: T.S.; Wheel sensor harness connector; Front; Rear.]
2. Turn ignition switch ON and check voltage between wheel sensor harness connector power supply terminal and ground.

| Wheel | Wheel sensor | Ground | Voltage |
|---|---|---|---|
| Front RH | 1 | — | 8 V or more |
| Front LH | 1 | — | 8 V or more |
| Rear RH | 1 | — | 8 V or more |
| Rear LH | 3 | — | 8 V or more |

OK or NG
  OK    >> Replace wheel sensor.
  NG    >> Replace ABS actuator and electric unit (control unit).

# [BRC-63] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Engine System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          ENGINE SIGNAL 1
          ENGINE SIGNAL 2
          ENGINE SIGNAL 3
          ENGINE SIGNAL 4
          ENGINE SIGNAL 5
          ENGINE SIGNAL 6
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-63] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Engine System › INSPECTION PROCEDURE › 2. CHECK ENGINE SYSTEM — 2007 350Z service manual, Brake Control System

1. Conduct an ECM self-diagnosis and repair or replace any non-standard items. Re-conduct ECM self-diagnosis.
2. Re-conduct ABS actuator and electric unit (control unit) self-diagnosis.
OK or NG
  OK    >> INSPECTION END
  NG    >> Repair or replace any non-standard items. Re-conduct the self-diagnosis.

# [BRC-63] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator and Electric Unit (Control Unit) › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          CONTROLLER FAILURE
Is the above displayed in the self-diagnosis display items?
  YES    >> Replace ABS actuator and electric unit (control unit). Re-conduct the self-diagnosis.
  NO    >> INSPECTION END

# [BRC-64] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator and Electric Unit (Control Unit) Power and Ground Systems › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          BATTERY VOLTAGE [ABNORMAL]
Is the above displayed in the self-diagnosis display items?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-64] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator and Electric Unit (Control Unit) Power and Ground Systems › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector, check terminal to see if it is deformed, disconnected, loose, etc., and if there is an error, repair or replace the terminal.
2. Securely reconnect the connector and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-64] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator and Electric Unit (Control Unit) Power and Ground Systems › INSPECTION PROCEDURE › 3. CHECK ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT) POWER AND GROUND CIRCUIT — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector E51.
[Figure SFIA1880E. Text in the figure: DISCONNECT; T.S.; ABS actuator and electric unit; (control unit) harness side; connector.]
2. Check continuity and voltage between ABS actuator and electric unit (control unit) connector and ground.

| Signal name | ABS actuator and electric unit (control unit) | Measurement condition | Voltage |
|---|---|---|---|
| Power supply | 29 | Ignition switch ON | Battery voltage (Approx. 12 V) |
| Power supply | 29 | Ignition switch OFF | Approx. 0 V |

[Figure SFIA1881E. Text in the figure: DISCONNECT; T.S.; ABS actuator and electric unit; (control unit) harness side; connector; 16,30.]

# [BRC-64] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator and Electric Unit (Control Unit) Power and Ground Systems › INSPECTION PROCEDURE › 3. CHECK ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT) POWER AND GROUND CIRCUIT (continued) — 2007 350Z service manual, Brake Control System

| Signal name | ABS actuator and electric unit (control unit) | Measurement condition | Continuity |
|---|---|---|---|
| Ground | 16, 30 | Ignition switch OFF | Yes |

OK or NG
  OK    >> Check battery (terminal looseness, power drop, etc.) Error. If there is an error, make repairs.
  NG    >> Corresponding harness circuit error. Repair the circuit.

# [BRC-65] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator Relay or ABS Motor Relay Power System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          IN ABS SOL
          OUT ABS SOL
          PUMP MOTOR
          MAIN RELAY
Is the above displayed in the self-diagnosis display item?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-65] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator Relay or ABS Motor Relay Power System › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector, check terminal to see if it is deformed, disconnected, loose, etc., and if there is an error, repair or replace the terminal.
2. Securely reconnect the connector and then perform self-diagnosis.
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-65] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator Relay or ABS Motor Relay Power System › INSPECTION PROCEDURE › 3. CHECK ABS ACTUATOR RELAY OR ABS MOTOR RELAY POWER CIRCUIT — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector E51.
2. For ABS actuator relay, measure the voltage between the connector terminal 1 and ground. For ABS motor relay, measure the voltage between connector terminal 15 and ground.
[Figure SFIA1882E. Text in the figure: DISCONNECT; T.S.; ABS actuator and electric unit; (control unit) harness side; connector; 1,15.]

| ABS actuator and electric unit (control unit) | Ground | Voltage |
|---|---|---|
| 1, 15 | — | Battery voltage (Approx. 12 V) |

OK or NG
  OK    >> GO TO 4
  NG    >> Error in the circuit between battery and ABS actuator
          and electric unit (control unit). Repair the circuit.

# [BRC-65] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › ABS Actuator Relay or ABS Motor Relay Power System › INSPECTION PROCEDURE › 4. CHECK ABS ACTUATOR AND ELECTRIC UNIT (CONTROL UNIT) GROUND CIRCUIT — 2007 350Z service manual, Brake Control System

Check continuity between ABS actuator and electric unit (control unit) connector and ground.
[Figure SFIA1883E. Text in the figure: DISCONNECT; T.S.; ABS actuator and electric unit; (control unit) harness side; connector; 16,30; SFIA1881E.]

| ABS actuator and electric unit (control unit) | Ground | Continuity |
|---|---|---|
| 16, 30 | — | Yes |

OK or NG
  OK    >> Replace ABS actuator and electric unit (control unit).
  NG    >> Open or short in harness. Repair or replace the harness.

# [BRC-66] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 1. CHECK SELF-DIAGNOSIS RESULTS — 2007 350Z service manual, Brake Control System

Check self-diagnosis results.
          Self-diagnosis results
          STOP LAMP SW
Is the above displayed in the self-diagnosis display item?
  YES    >> GO TO 2.
  NO    >> INSPECTION END

# [BRC-66] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 2. CHECK CONNECTOR — 2007 350Z service manual, Brake Control System

1. Disconnect ABS actuator and electric unit (control unit) connector and stop lamp switch connector E111, check the terminal for deformation, disconnection, looseness, and so on. If there is an error, repair or replace the terminal.
2. Securely reconnect the connector and conduct self-diagnosis.
3. Start engine
4. Repeat pumping brake pedal carefully several time, then perform self-diagnosis again
Is the result of self-diagnosis normal?
  YES    >> The connector terminal contact is loose, damaged, open or shorted.
  NO    >> GO TO 3.

# [BRC-66] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 3. CHECK STOP LAMP SWITCH — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect stop lamp switch connector E111.
[Figure SFIA3390E. Text in the figure: T.S.; Stop lamp switch connector.]
2. Disconnect stop lamp switch connector
3. Check continuity between stop lamp switch connector terminal 3 and 4.

| Stop lamp switch | Condition | Continuity |
|---|---|---|
| 3 – 4 | Release stop lamp switch (When brake pedal is depressed.) | Yes |
| 3 – 4 | Push stop lamp switch (When brake pedal is released.) | No |

OK or NG
  OK    >> GO TO 4.
  NG    >> Replace stop lamp switch. Refer to BR-8, "Components" .

# [BRC-67] TROUBLE DIAGNOSIS FOR SYSTEM [TCS/ABS] › Stop Lamp Switch System › INSPECTION PROCEDURE › 4. CHECK STOP LAMP SWITCH CIRCUIT — 2007 350Z service manual, Brake Control System

1. Turn ignition switch OFF and disconnect ABS actuator and electric unit (control unit) connector E51.
[Figure SFIA1884E. Text in the figure: DISCONNECT; T.S.; ABS actuator and electric unit; (control unit) harness side; connector.]
2. Check voltage between ABS actuator and electric unit (control unit) connector terminal and the ground.

| ABS actuator and electric unit (control unit) | Ground | Measurement condition | Voltage |
|---|---|---|---|
| 17 | — | Brake pedal depressed. | Battery voltage (Approx. 12 V) |
| 17 | — | Brake pedal not depressed. | Approx. 0 V |

OK or NG
  OK    >> INSPECTION END
  NG    >> Open or short in harness between ABS actuator and electric unit (control unit) and stop lamp
          switch. Repair or replace the harness.
