# [AV-57 to AV-62] NAVIGATION SYSTEM — System Description — 2007 350Z service manual, Audio, Visual and Navigation System — overview of this file

2007 Nissan 350Z (Z33, VQ35HR engine) factory service manual, section AV (Audio, Visual and Navigation System), AV-57 to AV-62 (AV.pdf pages 57–62), parts group 25915, Revision: 2006 November. Part 1 of 6 of the topic “NAVIGATION SYSTEM”.

In this file: System Description (AV-57); Component Description (AV-60); Component Parts Location (AV-61); Schematic (AV-62).

# [AV-57] NAVIGATION SYSTEM › System Description — 2007 350Z service manual, Audio, Visual and Navigation System

For Navigation System operation information, refer to Navigation System Owner's Manual.
**LOCATION DETECTION PRINCIPLE**
The navigation system periodically calculates the vehicle's current position according to the following three signals:
[Figure SKIB1058E. Text in the figure: internal vibrating gyroscope); Vehicle speed; (DVD-ROM driver with; sensor; NAVI C/U; GPS antenna.]
• Travel distance of the vehicle as determined by the vehicle speed sensor
• Turning angle of the vehicle as determined by the gyroscope (angular velocity sensor)
• Direction of vehicle travel as determined by the GPS antenna (GPS information)
The current position of the vehicle is then identified by comparing the calculated vehicle position with map data read from the DVD-ROM, which is stored in the DVD-ROM drive (map-matching), and indicated on the screen as a current-location mark. More accurate data is judged and used by comparing vehicle position detection results found by the GPS with the result by map-matching.

# [AV-57] NAVIGATION SYSTEM › System Description › LOCATION DETECTION PRINCIPLE (continued) — 2007 350Z service manual, Audio, Visual and Navigation System

The current vehicle position will be calculated by detecting the distance the vehicle moved from the previous calculation point and its direction.
[Figure SEL684V. Text in the figure: North; (θ+φ)°; θ°; Current; Previous; position; θ°: Previous forward direction of vehicle; φ°: Change in current forward direction of vehicle; l: Distance traveled from previous position.]
• Travel distance Travel distance calculations are based on the vehicle speed sensor input signal. Therefore, the calculation may become incorrect as the tires wear down. To prevent this, an automatic distance correction function has been adopted.
• Travel direction Change in the travel direction of the vehicle is calculated by a gyroscope (angular velocity sensor) and a GPS antenna (GPS information). They have both advantages and disadvantages.

# [AV-57] NAVIGATION SYSTEM › System Description › LOCATION DETECTION PRINCIPLE (continued) — 2007 350Z service manual, Audio, Visual and Navigation System

| Type | Advantage | Disadvantage |
|---|---|---|
| Gyroscope (angular velocity sensor) | Can detect the vehicle's turning angle quite accurately. | Direction errors may accumulate when vehicle is driven for long distances without stopping. |
| GPS antenna (GPS information) | Can detect the vehicle's travel direction (North/South/East/West). | Correct direction cannot be detected when vehicle speed is low. |

    More accurate traveling direction is detected because priorities are set for the signals from these two devices according to the situation.

# [AV-58] NAVIGATION SYSTEM › System Description › MAP-MATCHING — 2007 350Z service manual, Audio, Visual and Navigation System

Map-matching compares a current location detected by the method in the “Location Detection Principle” with a road map data from DVD- ROM stored in DVD-ROM drive.
[Figure SEL685V. Text in the figure: Road data; Map matching; Actual vehicle traced route; Vehicle route determined; by sensor signal; Display indication.]
**NOTE:**
The road map data is based on data stored in the DVD-ROM.
The vehicle position may not be corrected under the following circumstances and after driving for a certain time when GPS information is difficult to receive. In this case, the current-location mark on the display must be corrected manually.

# [AV-58] NAVIGATION SYSTEM › System Description › MAP-MATCHING (continued) — 2007 350Z service manual, Audio, Visual and Navigation System

• In map-matching, alternative routes to reach the destination will be shown and prioritized, after the road on which the vehicle is currently driven has been judged and the current-location mark has been repositioned. If there is an error in distance and/or direction, alternative routes will be shown in different order of priority, and the incorrect road can be avoided. If two roads are running in parallel, they are of the same priority. Therefore, the current-location mark may appear on either of them alternately, depending on maneuvering of the steering wheel and configuration of the road.
[Figure SEL686V. Text in the figure: Actual vehicle traced route; Vehicle route indicated on map display; Road data.]

# [AV-58] NAVIGATION SYSTEM › System Description › MAP-MATCHING (continued) — 2007 350Z service manual, Audio, Visual and Navigation System

• Map-matching does not function correctly when a road on which the vehicle is driving is new and not recorded in the DVD-ROM, or when road pattern stored in the map data and the actual road pattern are different due to repair. When driving on a road not present in the map, the map-matching function may find another road and position the current-location mark on it. Then, when the correct road is detected, the current-location mark may change to it.
[Figure SKIA0613E. Text in the figure: Actual vehicle traced route; Vehicle route indicated on map display; -Road data; ---Newly constructed road; (Road data not registered; on DVD-ROM map); •jo.]
• Effective range for comparing the vehicle position and travel direction calculated by the distance and direction with the road data read from the DVD-ROM is limited. Therefore, when there is an excessive gap between current vehicle position and the position on the map, correction by map-matching is not possible.

# [AV-59] NAVIGATION SYSTEM › System Description › GPS (GLOBAL POSITIONING SYSTEM) — 2007 350Z service manual, Audio, Visual and Navigation System

GPS (Global Positioning System) was developed for and is controlled by the US Department of Defense. The system utilizes GPS satellites (NAVSTAR), sending out radio waves while flying on an orbit around the earth at an altitude of approximately 21,000 km (13,100 miles). The GPS receiver calculates the vehicle's position in three dimensions (latitude/longitude/altitude) according to the time lag of the radio waves received from four or more GPS satellites (three-dimensional positioning). If radio waves were received only from three GPS satellites, the GPS receiver calculates the vehicle's position in two dimensions (latitude/longitude), and utilize the altitude data calculated previously with radio waves from four or more GPS satellites (two-dimensional positioning). Position correction by GPS is not available while the vehicle is stopped. Accuracy  of GPS will deteriorate under  the following conditions:
[Figure SEL526V. Text in the figure: GPS satellite; 000.]

# [AV-59] NAVIGATION SYSTEM › System Description › GPS (GLOBAL POSITIONING SYSTEM) (continued) — 2007 350Z service manual, Audio, Visual and Navigation System

• In two-dimensional positioning, GPS accuracy will deteriorate when altitude of the vehicle position changes.
• The accuracy can be even lower depending on the arrangement of the GPS satellites utilized for the positioning.
• Position detection is not possible when vehicle is in an area where radio waves from the GPS satellite do not reach, such as in a tunnel, parking lot in a building, and under an elevated highway. Radio waves from the GPS satellites may not be received when some object is located over the GPS antenna.
**NOTE:**
• Even a high-precision three dimensional positioning, the detection result has an error about 10 m (30ft).
• Because the signals of GPS satellite is controlled by the Tracking and Control Center in the United States, the accuracy may be degraded lower intentionally or the radio waves may stop.

# [AV-60] NAVIGATION SYSTEM › Component Description › NAVI CONTROL UNIT — 2007 350Z service manual, Audio, Visual and Navigation System

• NAVI control unit connects to the display unit and NAVI switch with communication lines.
[Figure SKIB4067E.]
• The gyro (angular speed sensor) and the DVD-ROM drive are built-in units that control the navigation functions.
• Signals are received from the gyro, the vehicle speed sensor, and the GPS antenna. Vehicle location is determined by combining these data with the data contained in the DVD-ROM map. Locations information is shown on display unit.
• NAVI control unit outputs ON signal and voice guidance signal to audio unit.

# [AV-60] NAVIGATION SYSTEM › Component Description › DVD-ROM Drive — 2007 350Z service manual, Audio, Visual and Navigation System

Maps, traffic control regulations, and other pertinent information can be easily read from the DVD-ROM (1).
[Figure SKIB4068E.]
**DVD-ROM**
• The DVD-ROM has maps, traffic control regulations, and other pertinent information.
• To improve DVD-ROM map matching and route determination functions, the DVD-ROM uses an exclusive Nissan format. Therefore, the use of a DVD-ROM provided by other manufacturers cannot be used.

# [AV-60] NAVIGATION SYSTEM › Component Description › DVD-ROM › Gyro (Angular Speed Sensor) — 2007 350Z service manual, Audio, Visual and Navigation System

• The oscillator gyro sensor is used to detect changes in vehicle steering angle.
• The gyro is built into the NAVI control unit.
**GPS ANTENNA**
The GPS antenna receives and amplifies the radio waves from the GPS satellites, and then transmits the GPS signal to NAVI control unit.
[Figure SKIB7375E. Text in the figure: Driver side view with instrument; upper panel removed; GPS antenna.]

# [AV-61] NAVIGATION SYSTEM › Component Description › DISPLAY UNIT — 2007 350Z service manual, Audio, Visual and Navigation System

• Display unit connects to the NAVI control unit and NAVI switch with communication lines.
[Figure SKIB7376E. Text in the figure: -Display unit; 000000.]
• Display unit receives RGB image signal from NAVI control unit, and RGB image is displayed.
**NAVI SWITCH**
• NAVI switch connects to the display unit and NAVI control unit with communication lines.
[Figure SKIB7377E. Text in the figure: NAVI switch; DEST; ROUTE; MAP; ZOON W; ZOON OUT; BACK; 000000.]
• Operation signal from NAVI switch is transmitted to NAVI control unit through display unit.

# [AV-61] NAVIGATION SYSTEM › Component Parts Location — 2007 350Z service manual, Audio, Visual and Navigation System

[Figure SKIB7546E. Text in the figure: GPS antenna; NAVI control unit; Display unit; NAVI switch; Luggage floor upper driver side; Driver side view with instrument; upper panel removed.]

# [AV-62] NAVIGATION SYSTEM › Schematic — 2007 350Z service manual, Audio, Visual and Navigation System

[Wiring diagram TKWT4081E. Text read from the wiring diagram (labels only, connections are in the drawing): WB; OB; 32:; 20:; 30:; 19:; To illumination system; *3; 44; *1 24:; 17:; *2 31:; 18:; NAVI SWITCH; 22 24; To audio system; : With BOSE system; : With base system; 15; 12 14; 68; 16; 70; : With A/T; : With M/T; DISPLAY UNIT; 69; 50; 48; 14; 19; 47; 12; 33; AUDIO UNIT; 46; 23; 44 45; 13; IGNITION SWITCH; 21; FUSE; ACC or ON; NAVI CONTROL UNIT; To CAN system;
[Wiring diagram TKWT4081E, text continued: BATTERY; ANTENNA; 73; GPS; DATA LINE; UNIFIED METER AND A/C AMP.; CONTROL MODULE); TRANSMISSION; A/T ASSEMBLY :; BACK-UP; AMP; RELAY; TCM; 65; SWIT; ON or START; 63; 91.]
