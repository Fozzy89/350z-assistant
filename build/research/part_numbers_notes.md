# part_numbers.json - research notes

Scope: genuine Nissan (OEM) part numbers for a 2007 Nissan 350Z (Z33) with the VQ35HR engine.
Researched 2026-12-26 from web pages only (no files downloaded, no sign-ins). Nothing was filled in from memory.

## Counts

385 entries.

| status | count | meaning |
|---|---|---|
| verified | 331 | the number in `oem_number` was read on two independent sources that both tie it to the 2007-08 350Z / VQ35HR |
| single-source | 47 | see the two kinds below |
| conflict | 7 | sources disagree; each side is recorded in `notes` |

The 47 single-source entries are two different kinds:

- **40 "chain" entries** - `notes` starts with `CURRENT NUMBER IS SINGLE-SOURCE:`. The earlier number (listed in `supersedes` and named in the note) is confirmed for the HR on both catalogs; only the newest replacement number in `oem_number` rests on one site (nissanpartsdeal's "Replaced by"). Fitment is solid; the newest suffix is the single-source part. Examples: oil filter 15208-65F0E, ignition coil 22448-JA11C, standard front pads D1060-1NC1B, MT/diff plug 32103-1MG0D.
- **7 genuinely weak entries**: oil pressure sensor 25070-CD00A, clutch hose gasket 46237-A4600, differential drain plug 32103-1MG0C, compression rod bushing 54570-AC70A (not confirmed for this car at all), the two "T20 (21W)" rear bulb type rows, and the "LED (no serviceable bulb)" row.

The 7 conflicts: rocker cover bolt 13224-AL60B (replacement number differs by site), LH VTC cover 13040-JK22B (current number unclear), rear axle shaft 39601-AR400 (side RH vs LH), rear caliper seal kit 44120-AL525 (replacement differs), driver wiper length (20 in vs 21 in), front turn signal bulb type (3457NA vs 3157), front 5W bulb 26261-C9903 (replacement differs).

## How to read the entries

- `oem_number` is the newest number found; older numbers are in `supersedes`. `status` describes the evidence for `oem_number` itself.
- 12 entries are **not Nissan part numbers** - their `part` text says so. They hold a size or type because that is what was asked for: wiper lengths (3), bulb types (D2S, 3457NA, T10 x2, T20 x2), the LED row, battery BCI Group 35, key fob cell CR2025. Filter them with: `oem_number` does not match `^[0-9A-Z]{5}-[0-9A-Z]{5,6}$`.
- Three numbers appear twice on purpose (same part, two uses): 22630-ED000 (coolant temp sensor and oil temp sensor), 32103-1MG0D (manual transmission drain/fill plugs and differential filler plug), 46237-A4600 (brake hose washer and clutch hose washer).
- RH = passenger side, LH = driver side (US car). "RH = bank 1, LH = bank 2" is Nissan convention and is NOT printed on the catalog rows - check the service manual.
- Quantities are the catalog "qty" values. A few are sums across two diagrams and say so in `notes`.

## Sources

Usable:

- **nissan4u.com** - US-market Z33 catalog with an engine/trim filter (`?config=c-vq35hr-touring-mt` etc.). Shows quantity, production dates and an "alternate" number. Primary source A.
- **nissanpartsdeal.com** - 2007 350Z catalog pages plus per-part pages with "Replaces" lists and a fitment table. Primary source B. Its 2007 pages mix VQ35DE and VQ35HR rows.
- **my350z.com** forum - second/third confirmation only (mainly the oil gallery gasket parts-list thread).
- autopartsprime.com - loads, but looks like the same catalog back-end as nissanpartsdeal, so it was never counted as an independent source.
- For the non-part-number rows: a 350Z owner's manual in HTML on music.manualsonline.com (2006-model-year edition, not the 2007 book), and the fitment guides autofiles.com, autopadre.com, cararac.com, auxito.com.
- The 2007 service manual already in `E:\350zPRO\build\fsm` was read (not changed) to check two points: sensor count and oil pressure switch naming.

Blocked (dropped, not worked around):

- HTTP 403: parts.nissanusa.com, parts.infinitiusa.com, z1motorsports.com, z1offroad.com, conceptzperformance.com, nissanparts.cc, nissan.oempartsonline.com, amayama.com, nissanpartsplus.com, tascaparts.com, nissanpartswarehouse.com, oemgenuineparts.com, nissanraceshopoemparts.com, nissanpartspro.com, coulterpartscenter.com, go-parts.com, parts.sullivanbrothersnissan.com, parts.nissanofwhitemarsh.com, parts.bentonnissanofcolumbia.com, parts.nissan.ca, pronissanparts.com, carid.com, partsouq.com, nissan.7zap.com, ebay.com, manualowl.com, manualzz.com.
- Other failures: courtesyparts.com (TLS handshake error), parts.com (certificate error), nissan.epc-data.com (timeout), justjap.com (429).
- Loads but not useful: megazip.net (no reachable part search), thezstore.com / enjukuracing.com / nissanraceshop.com (no OEM catalog numbers).

Because the two Z specialists (Z1, Concept Z) were blocked, their SKUs and cross-references are absent. Where a search-result snippet from a blocked page hinted at something (mostly left/right labels), the note says "unverified snippet" and it was not counted as a source.

## Requested parts NOT found or not fully verified

Engine
- **Spark plug tube seals**: no separate seal in either HR diagram. Only the rocker cover assemblies (13264-JK20A RH, 13264-JK20B LH), the perimeter gaskets (A3270-JK20A / A3270-JK20B) and one "Seal-Oil, Rocker Cover" 13276-4P100 (qty 1) are listed. That the tube seals are moulded into the cover could not be confirmed on a fetched page.
- **Oil pan gasket**: none for the HR. The HR diagram lists liquid gasket only (KP710-00150 -> 999MP-A7007P). 11121-31U00 / 11121-31U10 are VQ35DE parts.
- **Oil cooler O-ring**: not found for the HR. nissan4u's HR filter has no oil cooler group and nissanpartsdeal's oil cooler diagram is labelled VQ35DE only.
- **Rear main seal retainer**: only the seal 12279-3TS0A is in the HR diagram.
- **Knock sensor sub-harness**: not found.
- **Oil pressure switch**: no on/off switch found in the catalogs; only sensor 25070-CD00A (single-source). The service manual uses both "oil pressure switch" and "oil pressure sensor".

Timing
- Which bank each secondary chain tensioner (13070-JK21B / JK21C) and each IVT solenoid (23796-JK24B / ZE01C) belongs to is not stated in either catalog. Forum and snippets say JK21B / JK24B = right, JK21C / ZE01C = left - unconfirmed.
- Current number for the LH VTC cover (conflict entry).

Fuel
- **Fuel filter**: no separately serviced filter in either catalog.
- **Fuel gauge senders**: both numbers verified (25060-AL51A, 25060-CD00A) but which is main/sub or left/right is not stated.
- **EVAP vent control valve**: 14935-AM60B verified but shown unavailable; the later JF-series replacement is not confirmed for the 350Z.

Drivetrain
- **Clutch disc alone / release bearing**: not sold separately for the HR; only cover-with-disc 30205-JK40C and the CSC 306A1-JK40E.
- **Clutch damper**: only an "orifice assy" 30859-CF00B exists.
- **Differential mount bushing**: two insulators verified (55476-AG003, 55476-AR003); position of each, and which one is the commonly failed bushing, is not stated.
- **Differential drain plug**: original 32103-4N20C verified but discontinued; current 32103-1MG0C is pieced together (single-source).
- **Rear axle shaft side**: 39601-AR400 probably RH, but the two sites label it differently (conflict).
- Automatic-transmission-only parts were not researched beyond propeller shaft, final drive and radiator.

Brakes
- **Separate pad shim kit**: none listed; only hardware kits.
- **Current orderable pad numbers**: Brembo front D1060-CD00C, Brembo rear D4060-CD01B and standard rear 44060-EG00J are verified but nissanpartsdeal marks them discontinued without naming a replacement.
- **Rear ABS sensor**: one assembly 47900-AL505 (qty 1) plus two tone rings; whether one assembly serves both wheels is not stated.
- ABS actuator / control units and hard lines were skipped.

Suspension / steering
- **Compression rod bushing as a separate part**: not in either 350Z diagram (only the complete rods 54468-CD00C / 54469-CD00C). 54570-AC70A is recorded as unconfirmed.
- **Ball joints**: no separately serviced ball joint is listed; no entry.
- **Left/right** of the front and rear sway bar links, the outer tie rod ends and the rack boot kits is not printed on any page read.
- Which rear link/bolt is the toe adjuster vs the camber adjuster is not stated in catalog text.

Body / electrical
- **Cabin (in-cabin microfilter) filter**: no part number found. Neither catalog lists one in the 2007 heater/blower, cooling unit or control unit diagrams, and two my350z threads say the 350Z has none. Do not invent one.
- **Blower resistor / power transistor**: not found in the HVAC diagrams read.
- **A/C compressor O-rings**: not looked up.
- **Halogen headlight bulb**: none listed; the 2007 catalog shows xenon (D2S) headlamps only.
- **Rear turn vs back-up bulb**: two 21W numbers verified (26261-89962, 26261-89949) but which is which is not stated.
- **Battery group size** (Group 35) and **wiper lengths** come from aftermarket fitment guides, not Nissan.

## Systematic caveats

1. **Both catalogs republish Nissan's own parts data.** "Verified" means two separately run catalog sites agree, not two independent origins. Forum corroboration exists mainly for the gallery gasket / timing job.
2. **Page text reached me through an automated page reader** that can mis-read a character. Cross-site agreement guards against that. As a final check 10 catalog pages were fetched again and matched what had been recorded, and 6 more part pages were fetched to confirm replacement numbers. A single-source number has no such guard.
3. **Supersessions**: nissan4u shows an "alternate" number, which is not always a newer one. It was treated as a supersession only where nissanpartsdeal's "Replaced by" agrees.
4. **Build-date splits inside the 2007 model year** exist (changes around 12/2006, 02-05/2007): front timing cover, RH VTC cover gasket (23797-JK20A to 04/2007, then EY00A -> EY01A), intake manifold gasket (14035-JK20A to 08/2007, then 14035-JP00A), CSC, fuel pump, clutch cover. Notes give the dates; the car's build date or a VIN lookup decides.
5. **2008 model year differs** (catalog code "YEAR8", built from 08/2007): A/F sensors 22693-1NA0A instead of 22693-ZE00A, fuel cap 17251-EY80A instead of 17251-CE800. Reading "YEAR8" as 2008 MY is an inference from the start date.
6. **NISMO** is never named in either catalog. Rows coded `*C.VQ35HR.ENTHUSIA.MT` (equipment AUTC3, from 05/2007) are labelled NISMO by inference. A plain "Enthusiast MT" lookup can therefore return Brembo/NISMO parts.
7. **Brembo** applies to Track and Grand Touring (and the NISMO rows). Standard brakes changed at 08/2005, so 2003-05 non-Brembo parts do not fit.
8. **nissanpartsdeal's page titles and "Position" tags are auto-generated and often wrong** (pilot bushing titled "Clutch Pivot Ball", both axle shafts tagged "Rear Driver Side"). Entries use the Nissan description instead.
9. "Discontinued" / "unavailable" flags are as shown on nissanpartsdeal on the research date.
10. Diagram images could not be viewed, so where two similar parts share a name (two water inlet gaskets, two injector O-rings, three clutch hard lines) the notes say position is not established.

## DE-only numbers that turn up for "2007 350Z" (do not use on the HR)

- Clutch: external slave cylinder 30620-CD021 / 30620-CD00B, master cylinder 30610-CD015, clutch cover 30205-CD00B / CD00C, flywheel 12310-CD001. The HR uses concentric slave cylinder 306A1-JK40E.
- Ignition/air: spark plugs 22401-5M014/5/6, coil 22448-AL615 / AL61C, air filter 16546-V0100, drive belt 11720-4P10x.
- Gaskets/cooling: rocker cover gasket 13270-8J102 / 8J112, oil pan gasket 11121-31U00 / 31U10, rear seal retainer 12296-31U20 (inferred DE: absent from the HR diagram), oil cooler O-ring B1304-43U00 -> 21304-JA11A (it sits on nissanpartsdeal's VQ35DE-only oil cooler diagram), thermostat 21200-4W010, water pump 21010-AL52x.
- Timing/sensors: chain 13028-AC700, intake sprocket 13025-EA210, knock sensor 22060-2A000, rear O2 226A0-AM601 / 226A1-AM601, cam sensors 23731-AL616 / 6J906, throttle body 16119-8J10x, starter 23300-AM600, alternator 23100-CD010.
- Fuel: injector 16600-CD701, purge valve 14930-CD700.
- Steering/suspension: PS pump 49110-CF40A, rack 49001-CF100 / CF10A, inner tie rods 48521-AL686 / AL525, front sway bar bushing 54613-EG314, PS reservoir 49192-AA000.
- A/C compressor 92600-CD100 / CD10B.

## Other traps worth knowing

- The my350z gallery-gasket parts list has the VTC cover gasket sides swapped: both catalogs say 23797-EY01A = RH/passenger and 23797-JA10B = LH/driver.
- Cam sensor 23731-JA11B is listed qty 4. The service manual names four such sensors (camshaft position sensor PHASE bank 1 and 2, exhaust valve timing control position sensor bank 1 and 2). The crank sensor 23731-JA10C differs by one character.
- 15200-AR000 "Oil Filter Assy" (qty 2) is a small filter in the front timing cover, not the spin-on oil filter.
- Rocker cover gaskets really start with the letter A (A3270-JK20A/B) and the water pump with B (B1010-JK20A).
- Engine drain plug washer (11026-01M02 -> 11026-JA00A) is not the transmission/differential plug washer (11026-4N200).
- Radiator differs by transmission: 21410-EV00A manual, 21460-EV00A automatic.
- Lug nuts differ by wheel: 40224-V5510 -> 40224-6LW0A for most cars, 40224-24U00 -> 40224-ZP50A for coupe Track / GT and the NISMO rows.
- HR A/C compressor 92600-EV00A is marked discontinued with no replacement shown.
