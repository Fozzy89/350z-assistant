# [WT-22 to WT-28] TROUBLE DIAGNOSIS — Transmitter Wake Up Operation — 2007 350Z service manual, Road Wheels and Tires — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WT (Road Wheels and Tires), WT-22 to WT-28 (WT.pdf pages 22–28), parts group 00004, Revision: 2006 November. Part 2 of 3 of the topic “TROUBLE DIAGNOSIS”.

In this file: Transmitter Wake Up Operation (WT-22); CONSULT-III Function (BCM) (WT-22); Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) (WT-26).

# [WT-22] TROUBLE DIAGNOSIS › Transmitter Wake Up Operation › WITH ACTIVATION TOOL — 2007 350Z service manual, Road Wheels and Tires

1. With the activation tool (J-45295) pushed against the front-left transmitter, press the button for 5 seconds.
[Figure SEIA0460E.]
    • When ignition switch ON, as the low tire pressure warning lamp blinks per the follow diagram, the respective transmitter then must be woken up.
[Figure SEIA0378E. Text in the figure: Warning lamp blinking timing; Need to activation tire position; NO; a : 0.3sec; Front LH; OFF; b : 1.3sec; Front RH; Rear RH; Rear LH; a:2sec; b : 0.2sec; All tire.]
2. Register the ID of wheel that warning lamp flashes. When wake up of registered wheel has been completed, turn signal lamp flashes two times.
3. After completing wake up of all transmitters, make sure low tire pressure warning lamp goes out.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-22] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › CONSULT-III MAIN FUNCTION — 2007 350Z service manual, Road Wheels and Tires

CONSULT-III can display each diagnostic item using the diagnostic test modes shown following.

| BCM diagnosis part | Mode | Function |
|---|---|---|
| Air pressure monitor | Work support | This mode enables a technician to adjust some devices faster and more accurately by following the indications on CONSULT-III. |
| Air pressure monitor | Self-diagnostic results | Self-diagnostic results can be read and erased quickly. |
| Air pressure monitor | Data monitor | Input/Output data in the control unit can be read. |
| Air pressure monitor | Active test | Diagnostic Test Mode in with CONSULT-III drives some actuators apart from the control unit (BCM) and also shifts some parameters in a specified range. |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-22] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › ID Read — 2007 350Z service manual, Road Wheels and Tires

The registered ID number is displayed.
**ID Regist**
Refer to WT-21, "ID Registration Procedure" .

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-23] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › SELF-DIAG RESULTS MODE — 2007 350Z service manual, Road Wheels and Tires

**Display Item List**

| DTC | Diagnostic item | Diagnostic item is detected when ··· | Check items |
|---|---|---|---|
| C1704 | FLAT_TIRE_FL | Front-left tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| C1705 | FLAT_TIRE_FR | Front-right tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| C1706 | FLAT_TIRE_RR | Rear-right tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| C1707 | FLAT_TIRE_RL | Rear-left tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| C1708 | [NO_DATA]_FL | Data from front-left transmitter cannot be received. | WT-30 |
| C1709 | [NO_DATA]_FR | Data from front-right transmitter cannot be received. | WT-30 |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-23] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › SELF-DIAG RESULTS MODE (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| DTC | Diagnostic item | Diagnostic item is detected when ··· | Check items |
|---|---|---|---|
| C1710 | [NO_DATA]_RR | Data from rear-right transmitter cannot be received. | WT-30 |
| C1711 | [NO_DATA]_RL | Data from rear-left transmitter cannot be received. | WT-30 |
| C1712 | [CHECKSUM_ERR]_FL | Checksum data from front-left transmitter is malfunctioning. | WT-30 |
| C1713 | [CHECKSUM_ERR]_FR | Checksum data from front-right transmitter is malfunctioning. | WT-30 |
| C1714 | [CHECKSUM_ERR]_RR | Checksum data from rear-right transmitter is malfunctioning. | WT-30 |
| C1715 | [CHECKSUM_ERR]_RL | Checksum data from rear-left transmitter is malfunctioning. | WT-30 |
| C1716 | [PRESSDATA_ERR]_FL | Air pressure data from front-left transmitter is malfunctioning. | WT-31 |

# [WT-23] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › SELF-DIAG RESULTS MODE (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| DTC | Diagnostic item | Diagnostic item is detected when ··· | Check items |
|---|---|---|---|
| C1717 | [PRESSDATA_ERR]_FR | Air pressure data from front-right transmitter is malfunctioning. | WT-31 |
| C1718 | [PRESSDATA_ERR]_RR | Air pressure data from rear-right transmitter is malfunctioning. | WT-31 |
| C1719 | [PRESSDATA_ERR]_RL | Air pressure data from rear-left transmitter is malfunctioning. | WT-31 |
| C1720 | [CODE_ERROR]_FL | Function code data from front-left transmitter is malfunctioning. | WT-30 |
| C1721 | [CODE_ERROR]_FR | Function code data from front-right transmitter is malfunctioning. | WT-30 |
| C1722 | [CODE_ERROR]_RR | Function code data from rear-right transmitter is malfunctioning. | WT-30 |
| C1723 | [CODE_ERROR]_RL | Function code data from rear-left transmitter is malfunctioning. | WT-30 |

# [WT-23] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › SELF-DIAG RESULTS MODE (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| DTC | Diagnostic item | Diagnostic item is detected when ··· | Check items |
|---|---|---|---|
| C1724 | [BATT_VOLT_LOW]_FL | Battery voltage of front-left transmitter drops. | WT-30 |
| C1725 | [BATT_VOLT_LOW]_FR | Battery voltage of front-right transmitter drops. | WT-30 |
| C1726 | [BATT_VOLT_LOW]_RR | Battery voltage of rear-right transmitter drops. | WT-30 |
| C1727 | [BATT_VOLT_LOW]_RL | Battery voltage of rear-left transmitter drops. | WT-30 |
| C1729 | VHCL_SPEED_SIG_ERR | Vehicle speed signal is error. | WT-32 |

**NOTE:**
Before performing the self-diagnosis, be sure to register the ID, or else the actual malfunction location may be different from that displayed on CONSULT-III.

# [WT-24] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › DATA MONITOR MODE — 2007 350Z service manual, Road Wheels and Tires

**Display Item List**

| Monitor item (Unit) | Remarks |
|---|---|
| VEHICLE SPEED [km/h] or [mph] | Vehicle speed is displayed. |
| AIR PRESS FL [kpa] or [psi] | Tire pressure is displayed. |
| AIR PRESS FR [kPa] or [psi] | Tire pressure is displayed. |
| AIR PRESS RR [kpa] or [psi] | Tire pressure is displayed. |
| AIR PRESS RL [kpa] or [psi] | Tire pressure is displayed. |
| ID REGST FL 1 [DONE/YET] | Registration ID is displayed. |
| ID REGST FR 1 [DONE/YET] | Registration ID is displayed. |
| ID REGST RR 1 [DONE/YET] | Registration ID is displayed. |
| ID REGST RL 1 [DONE/YET] | Registration ID is displayed. |
| WARNING LAMP [ON/OFF] | Control status of low tire pressure warning lamp is displayed. |
| BUZZER [ON/OFF] | Buzzer in combination meter is displayed. |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-25] TROUBLE DIAGNOSIS › CONSULT-III Function (BCM) › ACTIVE TEST MODE — 2007 350Z service manual, Road Wheels and Tires

**NOTE:**
Before performing the self-diagnosis, be sure to register the ID, or else the actual malfunction location may be different from that displayed on CONSULT-III.
**TEST ITEM LIST**

| Test item | Content |
|---|---|
| FLASHER | This test is able to check to make sure that each turn signal lamp turns on. |
| HORN | This test is able to check to make sure that the horn sounds. |
| WARNING LAMP | This test is able to check to make sure that the warning lamp turns on. |
| ID REGIST WARNING | This test is able to check to make sure that the buzzer sounds or the warning lamp turns on. |
| FLAT TIRE WARNING | This test is able to check to make sure that the buzzer sounds or the warning lamp turns on. |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-26] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › DESCRIPTION — 2007 350Z service manual, Road Wheels and Tires

During driving, the low tire pressure warning system receives the signal transmitted from the transmitter installed in each wheel. The control unit (BCM) of this system has pressure judgement and trouble diagnosis functions.
**FUNCTION**
When the low tire pressure warning system detects low inflation pressure or another unusual symptom, the warning lamps in the combination meter comes on. To start the self-diagnostic results mode, ground terminal of the tire pressure warning check connector. The malfunction location is indicated by the warning lamp flashing. Refer to PG-41, "HARNESS" .

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-26] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › MALFUNCTION CODE CHART — 2007 350Z service manual, Road Wheels and Tires

| Code (warning lamp blinks) | Diagnosis item | Reference |
|---|---|---|
| 15 | Front-left tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| 16 | Front-right tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| 17 | Rear-right tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| 18 | Rear-left tire pressure drops to 190 kPa (1.90 kg/cm² , 28 psi) or less. | — |
| 21 | Transmitter no data (front - left) | WT-30 |
| 22 | Transmitter no data (front - right) | WT-30 |
| 23 | Transmitter no data (rear - right) | WT-30 |
| 24 | Transmitter no data (rear - left) | WT-30 |
| 31 | Transmitter checksum error (front - left) | WT-30 |
| 32 | Transmitter checksum error (front - right) | WT-30 |
| 33 | Transmitter checksum error (rear - right) | WT-30 |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-26] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › MALFUNCTION CODE CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| Code (warning lamp blinks) | Diagnosis item | Reference |
|---|---|---|
| 34 | Transmitter checksum error (rear - left) | WT-30 |
| 35 | Transmitter pressure data error (front - left) | WT-31 |
| 36 | Transmitter pressure data error (front - right) | WT-31 |
| 37 | Transmitter pressure data error (rear - right) | WT-31 |
| 38 | Transmitter pressure data error (rear - left) | WT-31 |
| 41 | Transmitter function code error (front - left) | WT-30 |
| 42 | Transmitter function code error (front - right) | WT-30 |
| 43 | Transmitter function code error (rear - right) | WT-30 |
| 44 | Transmitter function code error (rear - left) | WT-30 |
| 45 | Transmitter battery voltage low (front - left) | WT-30 |
| 46 | Transmitter battery voltage low (front - right) | WT-30 |
| 47 | Transmitter battery voltage low (rear - right) | WT-30 |

# [WT-26] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › MALFUNCTION CODE CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| Code (warning lamp blinks) | Diagnosis item | Reference |
|---|---|---|
| 48 | Transmitter battery voltage low (rear - left) | WT-30 |
| 52 | Vehicle speed signal | WT-32 |

# [WT-27] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART — 2007 350Z service manual, Road Wheels and Tires

| Diagnosis Item | Symptom (Ignition switch ON) | Low tire pressure warning lamp | Cause | Action |
|---|---|---|---|---|
| Low tire pressure warning lamp | Warning light comes on immediately and turns off after 1 second. | [Figure SEIA0592E] | All wheel transmitters are “activated” (working). | None (system OK) |
| Low tire pressure warning lamp | Warning light blinks on for 2 seconds, then turns off for 0.2 seconds-repeats. | [Figure SEIA0593E] | All wheel transmitters are not activated. | Activate all wheel transmitters. Refer to WT-22, "Transmitter Wake Up Operation" . |
| Low tire pressure warning lamp | Warning light blinks 1 time. | [Figure PEIA0073E] | Front LH wheel transmitter is not activated. | Activate front LH wheel transmitter. Refer to WT-22, "Transmitter Wake Up Operation" . |

Everyday words: tire pressure light flashing for a minute then stays on, TPMS fault.

# [WT-27] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| Diagnosis Item | Symptom (Ignition switch ON) | Low tire pressure warning lamp | Cause | Action |
|---|---|---|---|---|
| Low tire pressure warning lamp | Warning light blinks 2 times. | [Figure SEIA0595E] | Front RH wheel transmitter is not activated. | Activate front RH wheel transmitter. Refer to WT-22, "Transmitter Wake Up Operation" . |
| Low tire pressure warning lamp | Warning light blinks 3 times. | [Figure SEIA0596E] | Rear RH wheel transmitter is not activated. | Activate rear RH wheel transmitter. Refer to WT-22, "Transmitter Wake Up Operation" . |

[Figure SEIA0592E. Text in the figure: ON 1 sec > stays OFF.]
[Figure SEIA0593E. Text in the figure: ON 2 sec > OFF 0.2 sec.]
[Figure PEIA0073E. Text in the figure: Blinks 1 time; ON 0.3 sec > OFF 1.0 sec.]
[Figure SEIA0595E. Text in the figure: ON 0.3 sec > OFF 0.3 sec; Blinks 2 times.]

# [WT-27] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

[Figure SEIA0596E. Text in the figure: ON 0.3 sec > OFF 0.3 sec; Blinks 3 times.]

# [WT-28] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

| Diagnosis Item | Symptom (Ignition switch ON) | Low tire pressure warning lamp | Cause | Action |
|---|---|---|---|---|
| Low tire pressure warning lamp | Warning light blinks 4 times. | [Figure SEIA0597E] | Rear LH wheel transmitter is not activated. | Activate rear LH wheel transmitter. Refer to WT-22, "Transmitter Wake Up Operation" . |
| Low tire pressure warning lamp | Warning light comes on and does not turn off. | [Figure SEIA0598E] | Tire pressure is low. | Check tire pressure with CONSULT-III. Refer to WT-24, "DATA MONITOR MODE" . |
| Low tire pressure warning lamp | Warning light comes on and does not turn off. | [Figure SEIA0598E] | The fuse for combination meter from battery is pulled out. | Check the fuse for combination meter from battery. Install or replace (if needed). |

# [WT-28] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| Diagnosis Item | Symptom (Ignition switch ON) | Low tire pressure warning lamp | Cause | Action |
|---|---|---|---|---|
| Low tire pressure warning lamp | Warning light comes on and does not turn off. | [Figure SEIA0598E] | BCM connector pulled out. | Check BCM connector. Reconnect if needed. |
| Low tire pressure warning lamp | Warning light comes on and does not turn off. | [Figure SEIA0598E] | Low tire pressure or tire pressure monitoring system malfunction. | • Perform CONSULT-III Self- Diagnosis. Refer to WT-23, "SELF-DIAG RESULTS MODE" . – Perform ID Registration if needed. Refer to WT-21, "ID Registration Procedure" . |

# [WT-28] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

(table continued)

| Diagnosis Item | Symptom (Ignition switch ON) | Low tire pressure warning lamp | Cause | Action |
|---|---|---|---|---|
| Turn signal lamp | Turn signal lamp does not flash 2 times or horn does not sound after transmitter activation. | — | 1. Tool J-45295 (special service tool) battery low. 2. Ignition OFF during activation. 3. Tool J-45295 (special service tool) not positioned correctly. 4. Transmitters already activated. | 1. Install new battery. 2. Make sure ignition is ON during activation. 3. Position tool correctly during activation. 4. None |

[Figure SEIA0597E. Text in the figure: ON 0.3 sec > OFF 0.3 sec; Blinks 4 times.]
[Figure SEIA0598E. Text in the figure: Comes ON; stays ON; and.]
**NOTE:**

# [WT-28] TROUBLE DIAGNOSIS › Diagnosis Procedure with Warning Lamp Function (Without CONSULT-III) › LOW TIRE PRESSURE WARNING LAMP SYMPTOM CHART (continued) — 2007 350Z service manual, Road Wheels and Tires

If more than one wheel transmitter is NOT activated, the warning light blinking patterns for those wheels will combine. (Example: one blink/OFF/three blinks = Rear LH and Rear RH transmitters are not activated.)
