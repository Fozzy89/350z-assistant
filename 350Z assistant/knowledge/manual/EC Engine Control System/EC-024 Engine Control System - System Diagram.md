# [EC-24 to EC-28] ENGINE CONTROL SYSTEM — System Diagram — 2007 350Z service manual, Engine Control System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section EC (Engine Control System), EC-24 to EC-28 (EC.pdf pages 24–28), parts group 23710, Revision: 2006 November. Part 1 of 2 of the topic “ENGINE CONTROL SYSTEM”.

In this file: System Diagram (EC-24); Multiport Fuel Injection (MFI) System (EC-25); Electronic Ignition (EI) System (EC-27).

# [EC-24] ENGINE CONTROL SYSTEM › System Diagram — 2007 350Z service manual, Engine Control System

[Figure PBIB3466E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: CAN; communication; IG.]
  1. ECM    2. Data link connector    3. MIL
  4. Ignition switch    5. Cooling fan    6. PNP switch
          Exhaust valve timing control magnet
  7. A/F sensor 1    8. Heated oxygen sensor 2    9.
retarder
      Exhaust valve timing control position
  10.    11. PCV valve    12. Spark plug
      sensor
          Intake valve timing control solenoid
  13. Camshaft position sensor (PHASE) 14.    15. Fuel injector
          valve
          Intake valve timing control solenoid
  16. Engine coolant temperature sensor 17. Fuel injector    18.
valve
          Exhaust valve timing control position
  19. Camshaft position sensor (PHASE) 20. Spark plug    21.
sensor

# [EC-25] ENGINE CONTROL SYSTEM › System Diagram (continued) — 2007 350Z service manual, Engine Control System

Exhaust valve timing control magnet
    22.    23. A/F sensor 1    24. Heated oxygen sensor 2
        retarder
    25. Knock sensor    26. Crankshaft position sensor (POS)    27. Engine oil temperature sensor
    28. Knock sensor    29. Three way catalyst 1    30. Three way catalyst 2
    31. Three way catalyst 1    32. Three way catalyst 2    33. Muffler
          EVAP control system pressure sen-
    34. EVAP canister vent control valve    35.    36. EVAP service port
          sor
        EVAP canister purge volume con-
    37.    38. EVAP canister    39. Fuel camper
        trol solenoid valve
    40. Fuel pump    41. Fuel pressure regulator    42. Fuel level sensor
    43. Fuel tank temperature sensor    44. Fuel tank    45. Accelerator pedal position sensor
          Mass air flow sensor (with intake air
    46. Electric throttle control actuator    47. Throttle position sensor    48.
temperature sensor)
    49. Air cleaner    50. Electric throttle control actuator    51. Throttle position sensor
        Mass air flow sensor (with intake air
    52.    53. Air cleaner
        temperature sensor)

# [EC-25] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › INPUT/OUTPUT SIGNAL CHART — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) | Engine speed*³ Piston position | Fuel injection & mixture ratio control | Fuel injector |
| Camshaft position sensor (PHASE) | Engine speed*³ Piston position | Fuel injection & mixture ratio control | Fuel injector |
| Mass air flow sensor | Amount of intake air | Fuel injection & mixture ratio control | Fuel injector |
| Engine coolant temperature sensor | Engine coolant temperature | Fuel injection & mixture ratio control | Fuel injector |
| Air fuel ratio (A/F) sensor 1 | Density of oxygen in exhaust gas | Fuel injection & mixture ratio control | Fuel injector |
| Throttle position sensor | Throttle position | Fuel injection & mixture ratio control | Fuel injector |
| Accelerator pedal position sensor | Accelerator pedal position | Fuel injection & mixture ratio control | Fuel injector |

# [EC-25] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › INPUT/OUTPUT SIGNAL CHART (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Park/neutral position (PNP) switch | Gear position | Fuel injection & mixture ratio control | Fuel injector |
| Knock sensor | Engine knocking condition | Fuel injection & mixture ratio control | Fuel injector |
| Battery | Battery voltage*³ | Fuel injection & mixture ratio control | Fuel injector |
| Power steering pressure sensor | Power steering operation | Fuel injection & mixture ratio control | Fuel injector |
| Heated oxygen sensor 2*¹ | Density of oxygen in exhaust gas | Fuel injection & mixture ratio control | Fuel injector |
| Air conditioner switch | Air conditioner operation*² | Fuel injection & mixture ratio control | Fuel injector |
| Wheel sensor | Vehicle speed*² | Fuel injection & mixture ratio control | Fuel injector |

# [EC-25] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › INPUT/OUTPUT SIGNAL CHART (continued) — 2007 350Z service manual, Engine Control System

*1: This sensor is not used to control the engine system under normal conditions. *2: This signal is sent to the ECM through CAN communication line. *3: ECM determines the start signal status by the signals of engine speed and battery voltage.
**SYSTEM DESCRIPTION**
The amount of fuel injected from the fuel injector is determined by the ECM. The ECM controls the length of time the valve remains open (injection pulse duration). The amount of fuel injected is a program value in the ECM memory. The program value is preset by engine operating conditions. These conditions are determined by input signals (for engine speed and intake air) from both the crankshaft position sensor and the mass air flow sensor.

# [EC-25] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › VARIOUS FUEL INJECTION INCREASE/DECREASE COMPENSATION — 2007 350Z service manual, Engine Control System

In addition, the amount of fuel injected is compensated to improve engine performance under various operating conditions as listed below. <Fuel increase>
• During warm-up
• When starting the engine
• During acceleration Hot-engine operation

# [EC-26] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › VARIOUS FUEL INJECTION INCREASE/DECREASE COMPENSATION (continued) — 2007 350Z service manual, Engine Control System

• When selector lever is changed from N to D (A/T models)
• High-load, high-speed operation
<Fuel decrease>
• During deceleration
• During high engine speed operation
**MIXTURE RATIO FEEDBACK CONTROL (CLOSED LOOP CONTROL)**
[Figure PBIB3020E. Text in the figure: CLOSED LOOP CONTROL; Injection pulse; Fuel; ECM; injector; Feedback; signal; injection; A/F sensor 1 k; Combustion; Engine.]

# [EC-26] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › MIXTURE RATIO FEEDBACK CONTROL (CLOSED LOOP CONTROL) (continued) — 2007 350Z service manual, Engine Control System

The mixture ratio feedback system provides the best air-fuel mixture ratio for driveability and emission control. The three way catalyst 1 can then better reduce CO, HC and NOx emissions. This system uses air fuel ratio (A/F) sensor 1 in the exhaust manifold to monitor whether the engine operation is rich or lean. The ECM adjusts the injection pulse width according to the sensor voltage signal. For more information about air fuel ratio (A/F) sensor 1, refer to EC-257, "DTC P0131, P0151 A/F SENSOR 1" . This maintains the mixture ratio within the range of stoichiometric (ideal air-fuel mixture). This stage is referred to as the closed loop control condition. Heated oxygen sensor 2 is located downstream of the three way catalyst 1. Even if the switching characteristics of air fuel ratio (A/F) sensor 1 shift, the air-fuel ratio is controlled to stoichiometric by the signal from heated oxygen sensor 2.

# [EC-26] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › MIXTURE RATIO FEEDBACK CONTROL (CLOSED LOOP CONTROL) › Open Loop Control — 2007 350Z service manual, Engine Control System

The open loop system condition refers to when the ECM detects any of the following conditions. Feedback control stops in order to maintain stabilized fuel combustion.
• Deceleration and acceleration
• High-load, high-speed operation
• Malfunction of air fuel ratio (A/F) sensor 1 or its circuit
• Insufficient activation of air fuel ratio (A/F) sensor 1 at low engine coolant temperature
• High engine coolant temperature
• During warm-up
• After shifting from N to D (A/T models)
• When starting the engine

# [EC-26] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › MIXTURE RATIO SELF-LEARNING CONTROL — 2007 350Z service manual, Engine Control System

The mixture ratio feedback control system monitors the mixture ratio signal transmitted from air fuel ratio (A/F) sensor 1. This feedback signal is then sent to the ECM. The ECM controls the basic mixture ratio as close to the theoretical mixture ratio as possible. However, the basic mixture ratio is not necessarily controlled as originally designed. Both manufacturing differences (i.e., mass air flow sensor hot wire) and characteristic changes during operation (i.e., fuel injector clogging) directly affect mixture ratio. Accordingly, the difference between the basic and theoretical mixture ratios is monitored in this system. This is then computed in terms of “injection pulse duration” to automatically compensate for the difference between the two ratios. “Fuel trim” refers to the feedback compensation value compared against the basic injection duration. Fuel trim includes short term fuel trim and long term fuel trim. “Short term fuel trim” is the short-term fuel compensation used to maintain the mixture ratio at its theoretical value. The signal from air fuel ratio (A/F) sensor 1 indicates whether the mixture ratio is RICH or LEAN compared to the theoretical value. The signal then triggers a reduction in fuel volume if the mixture ratio is rich, and an increase in fuel volume if it is lean.

# [EC-27] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › MIXTURE RATIO SELF-LEARNING CONTROL (continued) — 2007 350Z service manual, Engine Control System

“Long term fuel trim” is overall fuel compensation carried out long-term to compensate for continual deviation of the short term fuel trim from the central value. Such deviation will occur due to individual engine differences, wear over time and changes in the usage environment.
**FUEL INJECTION TIMING**
[Figure SEF179U. Text in the figure: • Sequential multiport fuel injection system; • Simultaneous multiport fuel injection system; No. 1 cylinder; No. 2 cylinder; No. 3 cylinder; 555; No. 4 cylinder; No. 5 cylinder; No. 6 cylinder; -1 engine cycle; 11 engine cycle.]
Two types of systems are used.

# [EC-27] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › FUEL INJECTION TIMING › Sequential Multiport Fuel Injection System — 2007 350Z service manual, Engine Control System

Fuel is injected into each cylinder during each engine cycle according to the firing order. This system is used when the engine is running.
**Simultaneous Multiport Fuel Injection System**
Fuel is injected simultaneously into all six cylinders twice each engine cycle. In other words, pulse signals of the same width are simultaneously transmitted from the ECM. The six fuel injectors will then receive the signals two times for each engine cycle. This system is used when the engine is being started and/or if the fail-safe system (CPU) is operating.

# [EC-27] ENGINE CONTROL SYSTEM › Multiport Fuel Injection (MFI) System › FUEL SHUT-OFF — 2007 350Z service manual, Engine Control System

Fuel to each cylinder is cut off during deceleration, operation of the engine at excessively high speeds or operation of the vehicle at excessively high speeds.

# [EC-27] ENGINE CONTROL SYSTEM › Electronic Ignition (EI) System › INPUT/OUTPUT SIGNAL CHART — 2007 350Z service manual, Engine Control System

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Crankshaft position sensor (POS) | Engine speed*² Piston position | Ignition timing control | Power transistor |
| Camshaft position sensor (PHASE) | Engine speed*² Piston position | Ignition timing control | Power transistor |
| Mass air flow sensor | Amount of intake air | Ignition timing control | Power transistor |
| Engine coolant temperature sensor | Engine coolant temperature | Ignition timing control | Power transistor |
| Throttle position sensor | Throttle position | Ignition timing control | Power transistor |
| Accelerator pedal position sensor | Accelerator pedal position | Ignition timing control | Power transistor |
| Knock sensor | Engine knocking | Ignition timing control | Power transistor |
| Park/neutral position (PNP) switch | Gear position | Ignition timing control | Power transistor |
| Battery | Battery voltage*² | Ignition timing control | Power transistor |

# [EC-27] ENGINE CONTROL SYSTEM › Electronic Ignition (EI) System › INPUT/OUTPUT SIGNAL CHART (continued) — 2007 350Z service manual, Engine Control System

(table continued)

| Sensor | Input Signal to ECM | ECM function | Actuator |
|---|---|---|---|
| Wheel sensor | Vehicle speed*¹ | Ignition timing control | Power transistor |

*1: This signal is sent to the ECM through CAN communication line. *2: ECM determines the start signal status by the signals of engine speed and battery voltage.
**SYSTEM DESCRIPTION**
Firing order: 1-2-3-4-5-6 The ignition timing is controlled by the ECM to maintain the best air-fuel ratio for every running condition of the engine. The ignition timing data is stored in the ECM. The ECM receives information such as the injection pulse width and camshaft position sensor (PHASE) signal. Computing this information, ignition signals are transmitted to the power transistor. During the following conditions, the ignition timing is revised by the ECM according to the other data stored in the ECM.
• At starting

# [EC-28] ENGINE CONTROL SYSTEM › Electronic Ignition (EI) System › SYSTEM DESCRIPTION (continued) — 2007 350Z service manual, Engine Control System

• During warm-up
• At idle
• At low battery voltage
• During acceleration
The knock sensor retard system is designed only for emergencies. The basic ignition timing is programmed within the anti-knocking zone, if recommended fuel is used under dry conditions. The retard system does not operate under normal driving conditions. If engine knocking occurs, the knock sensor monitors the condition. The signal is transmitted to the ECM. The ECM retards the ignition timing to eliminate the knocking condition.
