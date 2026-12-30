# [DI-4 to DI-9] COMBINATION METERS — System Description — 2007 350Z service manual, Driver Information System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section DI (Driver Information System), DI-4 to DI-9 (DI.pdf pages 4–9), parts group 24814, Revision: 2006 November. Part 1 of 4 of the topic “COMBINATION METERS”.

In this file: System Description (DI-4); Component Parts and Harness Connector Location (DI-8); Arrangement of Combination Meter (DI-9).

# [DI-4] COMBINATION METERS › System Description › UNIFIED METER CONTROL UNIT — 2007 350Z service manual, Driver Information System

• Speedometer, odo/trip meter, tachometer, fuel gauge and water temperature gauge are controlled by the unified meter control unit, which is built into the combination meter. Unified meter control unit receives a signals from unified meter and A/C amp.
• Warning lamp and indicator lamp of combination meter are controlled by signals drawn from the unified meter and A/C amp.
• Odo/trip meter and A/T indicator segments can be checked in self-diagnosis mode.
• Meters/gauges can be checked in self-diagnosis mode.

# [DI-4] COMBINATION METERS › System Description › UNIFIED METER AND A/C AMP. — 2007 350Z service manual, Driver Information System

Refer to DI-44, "COMBINATION METER CONTROL FUNCTION"  in “UNIFIED METER AND A/C AMP”.
**POWER SUPPLY AND GROUND CIRCUIT**
Power is supplied at all times
• through 10A fuse [No. 19, located in the fuse block (J/B)]
• to combination meter terminal 24.
With the ignition switch in the ON or START position, power is supplied
• through 10A fuse [No. 14, located in the fuse block (J/B)]
• to combination meter terminal 23.
With the ignition switch in the ACC or ON position, power is supplied
• through 10A fuse [No. 6, located in the fuse block (J/B)]
• to combination meter terminal 14.
Ground is supplied
• to combination meter terminals 10, 11 and 12
• through body grounds M30 and M66.

# [DI-4] COMBINATION METERS › System Description › SPEEDOMETER — 2007 350Z service manual, Driver Information System

• VDC/TCS/ABS control unit [with VDC] or ABS actuator and electric unit (control unit) [without VDC] provides a vehicle speed signal to the unified meter and A/C amp. with CAN communication line.
• Unified meter and A/C amp. converts the vehicle speed signal to the 8-pulse signal, and outputs the vehicle speed signal (8-pulse) to combination meter.
• Combination meter indicates the vehicle speed according to vehicle speed signal (8-pulse).
[Figure PKIC4371E. Text in the figure: Wheel sensor; Combination; meter; ABS actuator and electric unit; CAN L; (control unit); Unified meter and; or; CAN H; A/C amp.; Vehicle; VDC/TCS/ABS control unit; speed; Speedometer; signal; (8-pulse).]

# [DI-5] COMBINATION METERS › System Description › TACHOMETER — 2007 350Z service manual, Driver Information System

• ECM provides engine speed signal to unified meter and A/C amp. with CAN communication line.
• Unified meter and A/C amp. transmits engine speed signal to combination meter with communication line.
• Combination meter indicates the engine speed according to engine speed signal.
[Figure PKIB7631E. Text in the figure: Combination meter; Crankshaft; CAN L; Communication; position; ECM; Unified meter and; line; sensor (POS); CAN H; A/C amp.; Engine speed; signal; Tachometer.]

# [DI-5] COMBINATION METERS › System Description › WATER TEMPERATURE GAUGE — 2007 350Z service manual, Driver Information System

• ECM provides engine coolant temperature signal to unified meter and A/C amp. with CAN communication line.
• Unified meter and A/C amp. transmits engine coolant temperature signal to combination meter with communication line.
• Combination meter indicates the engine coolant temperature according to engine coolant temperature signal.
[Figure PKIB7632E. Text in the figure: Combination meter; Engine coolant; CAN L; Communication; temperature; ECM; Unified meter and; line; sensor; CAN H; A/C amp.; Water temperature; gauge; signal.]

# [DI-5] COMBINATION METERS › System Description › FUEL GAUGE — 2007 350Z service manual, Driver Information System

• Unified meter and A/C amp. reads a resistor signal from fuel level sensor.
Signal is supplied
– from unified meter and A/C amp. terminal 36
– through fuel level sensor unit and fuel pump (main) terminals 5 and 2, and
– through fuel level sensor unit (sub) terminals 2 and 1
– to unified meter and A/C amp. terminal 28.
• Unified meter and A/C amp. provides a fuel level signal to combination meter with communication line.
• Combination meter indicates the approximate fuel level according to fuel level signal.

Everyday words: fuel gauge wrong, fuel gauge stuck, low fuel light.

# [DI-5] COMBINATION METERS › System Description › ODO/TRIP METER — 2007 350Z service manual, Driver Information System

• VDC/TCS/ABS control unit [with VDC] or ABS actuator and electric unit (control unit) [without VDC] provides a vehicle speed signal to the unified meter and A/C amp. with CAN communication line.
• Unified meter and A/C amp. converts the vehicle speed signal to the 8-pulse signal, and outputs the vehicle speed signal (8-pulse) to combination meter.
• Combination meter uses the vehicle speed signal (8-pulse) to calculate the mileage, and displays it.

# [DI-6] COMBINATION METERS › System Description › ODO/TRIP METER › How to Change The Display — 2007 350Z service manual, Driver Information System

Pressing the odo/trip meter switch toggles the display mode in the following order.
[Figure PKIC4659E. Text in the figure: The display is changed by pressing the odo/trip meter switch.; Press (For less than 1 sec.); 12345; 5hE21; 6.7; 8.9; Press to reset; Push for reset; (For more; Release; than 1 sec.); ShE21; 0.0; → : Press or release; the odo/trip meter switch.]
• The odo/trip meter display mode toggling and trip display resetting can be identified by the time elapsed from pressing the odo/trip meter switch to releasing it.
• When resetting with “trip A” displayed, only “trip A” is reset. (The “trip B” functions in the same way.)
**NOTE:**
The record of the odo meter is kept even if the battery cable is disconnected. The record of the trip meter is erased when the battery cable is disconnected.

# [DI-6] COMBINATION METERS › System Description › ILLUMINATION CONTROL › Daytime Mode — 2007 350Z service manual, Driver Information System

When ignition switch is turned ON, combination meter and triple meter illumination is turned ON by unified meter control unit.
**Nighttime Mode**
• Unified meter control unit is transferred to nighttime mode, with ignition switch turned ON and position light request signal from BCM with CAN communication.
• When in nighttime mode, trip computer switch, and illumination control switch illumination turns ON by unified meter control unit. Each illumination is controlled by unified meter control unit.
• Each illumination can be adjusted to 16 step by illumination control switch in nighttime mode.
[Figure SKIA7096E. Text in the figure: Illumination control switch; Brighten; Darken.]
**NOTE:**
For further details of illumination circuit, refer to LT-156, "ILLUMINA- TION" .

# [DI-7] COMBINATION METERS › System Description › SHIFT-UP INDICATOR — 2007 350Z service manual, Driver Information System

• Shift-up indicator can be used when shifting up at a constant engine speed from any gear while driving. It becomes a guide for shift-up timing.
[Figure PKIA2097E. Text in the figure: x1000r/min; REV.]
• Shift-up indicator flashes approximately 500 rpm before reaching the engine speed set. It illuminates when reaching the engine speed set.
Shift-up engine speed can be set by the shift-up indicator setting mode on trip computer. Refer to DI-29, "Shift-up Indicator Setting Mode" .
**NOTE:**
• There may be a time lag between the shift-up indicator illumination and the tachometer indication.
• If the battery cable is disconnected, the set engine speed becomes 7,000 rpm.

# [DI-7] COMBINATION METERS › System Description › FAIL-SAFE — 2007 350Z service manual, Driver Information System

Combination meter performs fail-safe operation when unified meter and A/C amp. communication is malunction.

| Function |  | Fail-safe operation |
|---|---|---|
| Speedometer |  | Return to zero |
| Tachometer |  | Reset to zero |
| Fuel gauge |  | Reset to zero |
| Water temperature gauge |  | Reset to zero |
| Illumination control | Combination meter illumination | Change to nighttime mode |
| Odo/trip meter |  | Integrate in response to 8-pulse input |
| A/T indicator |  | The display turns OFF |
| Meter buzzer |  | The meter buzzer turns OFF |
| Warning lamp/indicator lamp | ABS warning lamp | The lamp turns ON |
| Warning lamp/indicator lamp | VDC OFF indicator lamp | The lamp turns ON |
| Warning lamp/indicator lamp | TCS OFF indicator lamp | The lamp turns ON |
| Warning lamp/indicator lamp | SLIP indicator lamp | The lamp turns ON |
| Warning lamp/indicator lamp | Brake warning lamp | The lamp turns ON |
| Warning lamp/indicator lamp | Tire pressure warning lamp | The lamp turns ON |

# [DI-7] COMBINATION METERS › System Description › FAIL-SAFE (continued) — 2007 350Z service manual, Driver Information System

(table continued)

| Function |  | Fail-safe operation |
|---|---|---|
| Warning lamp/indicator lamp | A/T CHECK lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | Oil pressure warning lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | Door warning lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | High beam indicator lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | Turn signal indicator lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | Malfunction indicator lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | CRUISE indicator lamp | The lamp turns OFF |
| Warning lamp/indicator lamp | SET indicator lamp | The lamp turns OFF |

# [DI-8] COMBINATION METERS › Component Parts and Harness Connector Location — 2007 350Z service manual, Driver Information System

[Figure PKIC5125E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: Combination meter; MM19; 10A; 15A; 100; 120; 140—; 160; -10A; Fuse block (J/B) fuse layout; Unified meter and A/C amp.; M48; M49; M50; View with istrument lower panel; (passenger) removed; ECM; ABS actuator and; electric unit; (control unit); E51; VDC/TCS/ABS control unit; E118; ECM harness connector; F101; II; View with rear floor box and inspection; View with luggage floor finisher mask; hole cover removed passenger side; driver side; fuel pump (main); Fuel level sensor unit and; Fuel level sensor unit (sub); B28; B27.]

# [DI-9] COMBINATION METERS › Arrangement of Combination Meter — 2007 350Z service manual, Driver Information System

[Figure SKIB9134E. Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them. Text in the figure: CRUISE; WA; SET; ×1000r/min; 100; 120; 160 120; \H; km/h; 300-; 140; 240-; MPH; 160; SOON; RS; VDC; WV; SLIP; CHECK; AT; TCS; VT; ABS:; TS; BRAKE :; REV; 101112; M19; 131415; M207; HF; : For U.S.A.; : For Canada; M208; : With A/T; (BROWN); : With M/T; :Roadster models; :With ASCD; * THIS CONNECTOR IS NOT SHOWN IN "HARNESS LAYOUT", PG SECTION.; : With VDC system; : With TCS without VDC system; : With VDC system or TCS; Bulb wattage : 1.4W;
[Figure SKIB9134E, text continued: ) : Bulb socket color.]
