# [known issues] Idle surges, hunts or dips and the idle relearn will not complete, usually after throttle-body cleaning or a battery disconnect (2007 ECM software) — 2007 350Z known problem

Applies to: 2007 HR in particular (owners blame the 2007 ECM software); Nissan bulletin NTB-11-019 names the 2007-2008 350Z. Evidence: well documented (several independent sources).
Symptoms: Idle hunting up and down (one owner measured 1,200-2,000 rpm) or sitting high after the throttle bodies were cleaned; Idle relearn appears to work, then the high idle returns after the next restart; Bulletin wording: engine hesitation at idle and engine speed dropping when decelerating; Low, pulsing idle around 500-600 rpm reported on a 2008.

# [known issues] Idle surges, hunts or dips and the idle relearn will not complete, usually after throttle-body cleaning or a battery disconnect (2007 ECM software) — 2007 350Z known problem (continued)

Likely cause: The HR has two electronic throttle bodies and the ECM stores a learned idle airflow. Cleaning the throttle bodies (or losing battery power) changes the airflow relative to what the ECM has learned, and the relearn must then be completed. Several 2007 owners found the relearn would not hold however often it was repeated and concluded the 2007 ECM software has an idle-relearn bug; they were cured by a software update, in some cases only by having a tuner load 2008 software. Owners are emphatic that the throttle bodies themselves are normally not faulty.

# [known issues] Idle surges, hunts or dips and the idle relearn will not complete, usually after throttle-body cleaning or a battery disconnect (2007 ECM software) — 2007 350Z known problem (continued)

How to confirm: Check the history: did the symptom start right after throttle-body cleaning, battery disconnect or ECM work? Carry out the three factory learning procedures in order - accelerator pedal released position learning, throttle valve closed position learning, then idle air volume learning - with every precondition in the manual met (owners stress a fully warm engine, good battery voltage and electrical loads off). If the relearn repeatedly fails or does not survive a restart on a 2007, the ECM software level is the next suspect; ask a Nissan dealer to check the car against bulletin NTB-11-019.
Fix: Complete the idle learning procedures (EC section, around EC-72 to EC-78. If that will not hold on a 2007, owners report the cure is updated ECM software: the latest Nissan software for some, and for others only 2008 software loaded by a tuner. Do not buy replacement throttle bodies as a first step.
Nissan bulletins: NTB-11-019.

# [known issues] Idle surges, hunts or dips and the idle relearn will not complete, usually after throttle-body cleaning or a battery disconnect (2007 ECM software) — 2007 350Z known problem (continued)

Limits of the evidence: The Nissan bulletin file has only the one-line NHTSA summary of NTB-11-019 (dated 2011-02-28, NHTSA ID 10037979); its service procedure was not available to read, so what the bulletin tells the dealer to do is NOT confirmed here. Owner-reported software identifiers (unverified): a Nissan revision for the 2007 HR from EV11A to EV11C; one 2007 Nismo ECM moved by a tuner from EV12C to a 2008 file EV52D. CONTRADICTIONS: one 2007 owner got the relearn to work with salvaged throttle bodies and no reflash; one owner fixed a non-holding relearn by leaving the battery disconnected overnight while another said that should not be needed
Source sites: my350z.com, carcomplaints.com.
