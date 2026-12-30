# [WT-10 to WT-12] TIRE PRESSURE MONITORING SYSTEM — 2007 350Z service manual, Road Wheels and Tires — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section WT (Road Wheels and Tires), WT-10 to WT-12 (WT.pdf pages 10–12), parts group 40300, Revision: 2006 November.

In this file: System Components (WT-10); System Description (WT-10); Can Communication (WT-12).

# [WT-10] TIRE PRESSURE MONITORING SYSTEM › System Components — 2007 350Z service manual, Road Wheels and Tires

[Figure SEIA0582E. Text in the figure: Low tire pressure warning lamp; Remote keyless entry; receiver; Transmitter; BCM.]

Everyday words: tire pressure light flashing for a minute then stays on, TPMS light meaning.

# [WT-10] TIRE PRESSURE MONITORING SYSTEM › System Description › TRANSMITTER — 2007 350Z service manual, Road Wheels and Tires

A sensor-transmitter (1) integrated with a valve is installed on a wheel (2), and transmits a detected air pressure signal in the form of a radio wave.
[Figure SEIA0768E.]
          [white arrow] : Outside
**REMOTE KEYLESS ENTRY RECEIVER**
The remote keyless entry receiver receives the air pressure signal transmitted by the transmitter in each wheel.
[Figure SEIA0431E. Text in the figure: View with instrument lower passenger; panel removed; Remote keyless; entry receiver; Passenger; door speaker.]

Everyday words: tire pressure light flashing for a minute then stays on, TPMS light meaning.

# [WT-11] TIRE PRESSURE MONITORING SYSTEM › System Description › BCM (BODY CONTROL MODULE) — 2007 350Z service manual, Road Wheels and Tires

The BCM reads the air pressure signal received by the remote keyless entry receiver, and controls the low tire pressure warning lamp operations. It also has a judgement function to detect a system malfunction.
[Figure SEIA0591E. Text in the figure: View with the dash side finisher (LH) removed; BCM (Body Control Module).]
**LOW TIRE PRESSURE WARNING LAMP**
The combination meter receives tire pressure status from the BCM using CAN communication. When a low tire pressure condition is sensed by the BCM, the combination meter low tire pressure warning lamp are activated.
[Figure SEIA0434E. Text in the figure: Low tire pressure; warning lamp.]

Everyday words: tire pressure light flashing for a minute then stays on, TPMS light meaning.

# [WT-11] TIRE PRESSURE MONITORING SYSTEM › System Description › LOW TIRE PRESSURE WARNING LAMP › Low tire pressure warning lamp indication — 2007 350Z service manual, Road Wheels and Tires

| Condition | Low tire pressure warning lamp |
|---|---|
| Less than 190 kPa (1.90 kg/cm² , 28 psi) [Note] | ON |
| Low tire pressure warning system malfunction [Other diagnostic item] | Warning lamp flashes 1 min, then turns ON. |

**NOTE:**
Standard air pressure is for 240 kpa (2.4 kg/cm² , 35 psi) vehicles.

Everyday words: tire pressure light flashing for a minute then stays on, TPMS light meaning.

# [WT-12] TIRE PRESSURE MONITORING SYSTEM › Can Communication › SYSTEM DESCRIPTION — 2007 350Z service manual, Road Wheels and Tires

CAN (Controller Area Network) is a serial communication line for real time application. It is an on-vehicle multiplex communication line with high data communication speed and excellent error detection ability. Many electronic control units are equipped onto a vehicle, and each control unit shares information and links with other control units during operation (not independent). In CAN communication, control units are connected with 2 communication lines (CAN H line, CAN L line) allowing a high rate of information transmission with less wiring. Each control unit transmits/receives data but selectively reads required data only. Refer to LAN-49, "CAN Communication Signal Chart" .

Everyday words: tire pressure light flashing for a minute then stays on, TPMS light meaning.
