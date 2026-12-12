# North Pole Penguins | Aircraft wiring and harness guide

**NPP-E03 · Revision 04 · 12 December 2026 · ES 3863-02**

**Power hold.** The project overview reports smoke at the LiPo-to-distribution connector in December. The October repair predates that report. Keep the battery disconnected until the lab supervisor clears the assembly. Record the outcome on sheet 10.

## Open the set

- **KiCad 10** — Extract the entire folder. Open `Penguin_Wiring_v4.kicad_pro` and select its schematic. Double-click a sheet in the green index on sheet 01 or use the Hierarchy Navigator. Keep all twelve schematic files, the local symbol library, symbol table and drawing sheet together.
- **PDF** — Select a device or index entry on sheet 01. The numbered photo markers on sheet 03 open their harness drawings. Use INDEX to return, or select a sheet number on the inspection record or wire lists. Print landscape on A3 at 100% for full size.
- **Inspection copy** — Use a PDF reader with form support. Save a separate copy with the aircraft identifier and inspection date. Sheet 10 holds findings and review details. Sheets 11 and 12 have one result field for each modeled conductor.
- **CSV** — `Harness_schedule.csv` retains the supplied 43 rows and their original wire IDs. PDF entries and CSV entries are independent.

## Drawing register

| Sheet | Subject | What to find |
|---|---|---|
| 01 | System wiring | H01–H06 cable groups and clickable sheet index |
| 02 | Airframe | Arm position, breakout socket, I/O pin, intended rotation and inferred firmware assignment |
| 03 | Controller | Five occupied ports keyed to the photo, with the Pixhawk arrow forward |
| 04 | H01 · Propulsion | Battery input and four ESC DC pairs. A+ through D− are destination labels |
| 05 | H02 · Controller power | POWER2 plug and expected PM02 connections. Compare sensor inputs with the installed monitor |
| 06 | H03 · Motor control | Ten input conductors and four ESC pairs. OUT 2–5 correspond to arms C, B, A and D |
| 07 | H04 · Receiver | X8R SBUS, 5 V and return. Pins 3 and 4 are empty |
| 08 | H05 · Telemetry | TELEM1 to the SiK radio by signal name. Confirm the black conductors individually |
| 09 | H06 · Payload | Relay control inference and unresolved supply and contact wiring |
| 10 | Inspection | Ten review items and sign-off fields |
| 11 | Wire list A | 22 conductors for propulsion, POWER2 and telemetry |
| 12 | Wire list B | 21 conductors for PWM and SBUS |

## Revision notes

Revision 04 keeps the sheet numbers from Revision 03 and adds both wire lists. Numbered terminal boxes and connector titles are part of the editable KiCad symbols. The port photo, socket map and airframe drawings distinguish physical connector order from software motor order.

Solid paths on the cable drawings follow team traces or photographs. Dashed paths show documented or expected connections. Dotted paths identify inferences. Color distinguishes circuits and functions. Use written color labels for insulation color. The drawings indicate routing and do not define dimensions or cable cut lengths.

The December photos take precedence over older references to POWER1 and OUT 1–4. The motor mapping assumes standard ArduPilot Quad X and awaits a parameter export. The 7 December GPIO log conflicts with the earlier PWM 7 label. The PDB-HEX guide specifies a single selectable Vx output. Both auxiliary supplies need tracing.

## What the checks cover

The KiCad 10.0.8 electrical rules check reported zero errors and zero warnings. The exported netlist matched both ends of the 43 conductors in the supplied schedule. Twenty passive terminal-group symbols represent the harness ends on sheets 04–08. Internal board connections are outside this model. The returns are listed separately for tracing.

The motor phase bundles and H06 paths are editable graphics. Their order and terminations are unresolved. They are excluded from the conductor list. The electrical rules check cannot verify physical continuity, voltage, firmware, battery condition or readiness for flight.

After editing, keep the diagrams and wire lists in sync. For a print export, plot all sheets in color without the background or drawing sheet. A native KiCad export preserves the hierarchy. The additional PDF navigation, bookmarks and form fields are part of the issued PDF.

## Evidence

Team records include the wiring transcript, December project overview, harness schedule, build and autonomy logs, prop_orientation.png, electromagnet wiring drawing and reference photographs. Seven photographs are embedded in the schematics.

- [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports)
- [Matek PDB-HEX Quick Start Guide](https://www.mateksys.com/downloads/manual/PDB-HEX_Manual.pdf)
- [ArduPilot Pixhawk 6C battery monitoring and GPIOs](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html)
- [ArduPilot output functions and Quad X mapping](https://ardupilot.org/plane/docs/common-rcoutput-mapping.html)
- [University of Maryland drone lab battery safety](https://facilities.robotics.umd.edu/dronelab/safety/batteries.html)
