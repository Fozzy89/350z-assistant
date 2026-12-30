# [AT-37 to AT-39] ON BOARD DIAGNOSTIC (OBD) SYSTEM — 2007 350Z service manual, Automatic Transmission — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AT (Automatic Transmission), AT-37 to AT-39 (AT.pdf pages 37–39), parts group 00028, Revision: 2006 November.

In this file: Introduction (AT-37); OBD-II Function for A/T System (AT-37); One or Two Trip Detection Logic of OBD-II (AT-37); OBD-II Diagnostic Trouble Code (DTC) (AT-37); Malfunction Indicator Lamp (MIL) (AT-39).

# [AT-37] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Introduction — 2007 350Z service manual, Automatic Transmission

The A/T system has two self-diagnostic systems. The first is the emission-related on board diagnostic system (OBD-II) performed by the TCM in combination with the ECM. The malfunction is indicated by the MIL (malfunction indicator lamp) and is stored as a DTC in the ECM memory but not the TCM memory. The second is the TCM original self-diagnosis indicated by the A/T CHECK indicator lamp. The malfunction is stored in the TCM memory. The detected items are overlapped with OBD-II self-diagnostic items. For detail, refer to AT-86, "SELF-DIAGNOSTIC RESULT MODE" .

# [AT-37] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Function for A/T System — 2007 350Z service manual, Automatic Transmission

The ECM provides emission-related on board diagnostic (OBD-II) functions for the A/T system. One function is to receive a signal from the TCM used with OBD-related parts of the A/T system. The signal is sent to the ECM when a malfunction occurs in the corresponding OBD-related part. The other function is to indicate a diagnostic result by means of the MIL (malfunction indicator lamp) on the instrument panel. Sensors, switches and solenoid valves are used as sensing elements. The MIL automatically illuminates in “One or Two Trip Detection Logic” when a malfunction is sensed in relation to A/T system parts.

# [AT-37] ON BOARD DIAGNOSTIC (OBD) SYSTEM › One or Two Trip Detection Logic of OBD-II › ONE TRIP DETECTION LOGIC — 2007 350Z service manual, Automatic Transmission

If a malfunction is sensed during the first test drive, the MIL will illuminate and the malfunction will be stored in the ECM memory as a DTC. The TCM is not provided with such a memory function.
**TWO TRIP DETECTION LOGIC**
When a malfunction is sensed during the first test drive, it is stored in the ECM memory as a 1st trip DTC (diagnostic trouble code) or 1st trip freeze frame data. At this point, the MIL will not illuminate. — 1st trip If the same malfunction as that experienced during the first test drive is sensed during the second test drive, the MIL will illuminate. — 2nd trip The “Trip” in the “One or Two Trip Detection Logic” means a driving mode in which self-diagnosis is performed during vehicle operation.

# [AT-37] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO READ DTC AND 1ST TRIP DTC — 2007 350Z service manual, Automatic Transmission

DTC and 1st trip DTC can be read by the following methods. ( with CONSULT-III or  GST) CONSULT-III or GST (Generic Scan Tool) Examples: P0705, P0720 etc. These DTC are prescribed by SAE J2012. (CONSULT-III also displays the malfunctioning component or system.)
• 1st trip DTC No. is the same as DTC No.
• Output of the diagnostic trouble code indicates that the indicated circuit has a malfunction. However, in case of the Mode II and GST, they do not indicate whether the malfunction is still occurring or occurred in the past and returned to normal. CONSULT-III can identify them as shown below, therefore, CONSULT-III (if available) is recommended.

# [AT-37] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO READ DTC AND 1ST TRIP DTC › Freeze Frame Data and 1st Trip Freeze Frame Data — 2007 350Z service manual, Automatic Transmission

The ECM has a memory function, which stores the driving condition such as fuel system status, calculated load value, engine coolant temperature, short term fuel trim, long term fuel trim, engine speed and vehicle speed at the moment the ECM detects a malfunction. Data which are stored in the ECM memory, along with the 1st trip DTC, are called 1st trip freeze frame data, and the data, stored together with the DTC data, are called freeze frame data and displayed on CONSULT-III or GST. The 1st trip freeze frame data can only be displayed on the CONSULT-III screen, not on the GST. For detail, refer to EC-116, "CONSULT-III Function (ENGINE)" . Only one set of freeze frame data (either 1st trip freeze frame data of freeze frame data) can be stored in the ECM. 1st trip freeze frame data is stored in the ECM memory along with the 1st trip DTC. There is no priority for 1st trip freeze frame data and it is updated each time a different 1st trip DTC is detected. However, once freeze frame data (2nd trip detection/MIL on) is stored in the ECM memory, 1st trip freeze frame data is no longer stored. Remember, only one set of freeze frame data can be stored in the ECM. The ECM has the following priorities to update the data.

# [AT-38] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO READ DTC AND 1ST TRIP DTC › Freeze Frame Data and 1st Trip Freeze Frame Data (continued) — 2007 350Z service manual, Automatic Transmission

| Priority | Items |  |
|---|---|---|
| 1 | Freeze frame data | Misfire — DTC: P0300 - P0306 Fuel Injection System Function — DTC: P0171, P0172, P0174, P0175 |
| 2 | Freeze frame data | Except the above items (Includes A/T related items) |
| 3 | 1st trip freeze frame data | 1st trip freeze frame data |

Both 1st trip freeze frame data and freeze frame data (along with the DTC) are cleared when the ECM memory is erased.

# [AT-38] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO ERASE DTC — 2007 350Z service manual, Automatic Transmission

The diagnostic trouble code can be erased by CONSULT-III, GST or ECM DIAGNOSTIC TEST MODE as described following.
• If the battery cable is disconnected, the diagnostic trouble code will be lost within 24 hours.
• When you erase the DTC, using CONSULT-III or GST is easier and quicker than switching the mode selector on the ECM.
The following emission-related diagnostic information is cleared from the ECM memory when erasing DTC related to OBD-II. For details, refer to EC-48, "Emission-related Diagnostic Information" .
• Diagnostic trouble codes (DTC)
• 1st trip diagnostic trouble codes (1st trip DTC)
• Freeze frame data
• 1st trip freeze frame data
• System readiness test (SRT) codes
• Test values

# [AT-38] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO ERASE DTC (WITH CONSULT-III) — 2007 350Z service manual, Automatic Transmission

1. The emission related diagnostic information in the TCM and ECM can be erased by selecting “ALL Erase” in the “Description” of “FINAL CHECK” mode with CONSULT-III.
**HOW TO ERASE DTC (WITH GST)**
1. If the ignition switch stays ON after repair work, be sure to turn ignition switch OFF once. Wait at least 10 seconds and then turn it ON (engine stopped) again.
2. Perform AT-92, "OBD-II SELF-DIAGNOSTIC PROCEDURE (WITH GST)" . (The engine warm-up step can be skipped when performing the diagnosis only to erase the DTC.)
3. Select Mode 4 with GST (Generic Scan Tool). For details, refer to EC-125, "Generic Scan Tool (GST) Function" .

# [AT-38] ON BOARD DIAGNOSTIC (OBD) SYSTEM › OBD-II Diagnostic Trouble Code (DTC) › HOW TO ERASE DTC (NO TOOLS) — 2007 350Z service manual, Automatic Transmission

The A/T CHECK indicator lamp is located on the instrument panel.
1. If the ignition switch stays ON after repair work, be sure to turn ignition switch OFF once. Wait at least 10 seconds and then turn it ON (engine stopped) again.
2. Perform AT-92, "TCM SELF-DIAGNOSTIC PROCEDURE (NO TOOLS)" . (The engine warm-up step can be skipped when performing the diagnosis only to erase the DTC.)
3. Perform “OBD-II SELF-DIAGNOSTIC PROCEDURE (No tools)”. Refer to EC-61, "How to Erase DTC" .

# [AT-39] ON BOARD DIAGNOSTIC (OBD) SYSTEM › Malfunction Indicator Lamp (MIL) › DESCRIPTION — 2007 350Z service manual, Automatic Transmission

The MIL is located on the instrument panel.
[Figure SEF217U. Text in the figure: SERVICE; ENGINE; SOON.]
1. The MIL will light up when the ignition switch is turned ON without the engine running. This is a bulb check.
• If the MIL does not light up, refer to DI-56, "WARNING LAMPS" , or see EC-716, "MIL AND DATA LINK CONNECTOR" .
2. When the engine is started, the MIL should go off. If the MIL remains on, the on board diagnostic system has detected an engine system malfunction.
