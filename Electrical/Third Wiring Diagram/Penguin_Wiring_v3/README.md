# Penguin drone wiring · Revision 3

North Pole Penguins | ES 3863-02 | 12 December 2026 | Drawing NPP-E03

**Power hold.** The December project overview reports smoke at the LiPo-to-distribution connector. Keep the battery disconnected pending lab inspection and clearance. The October replacement occurred earlier. Use sheet 10 to record the finding.

## Open the drawings

- **KiCad 10** — Extract the whole folder. Open `Penguin_Wiring_v3.kicad_pro`, then the schematic of the same name. Double-click a green sheet on page 1 or use the Hierarchy Navigator. All photos and symbol definitions are embedded. Keep the local symbol library, table, drawing sheet and nine child schematics with the project.
- **PDF** — Select a sheet on page 1. Select INDEX in the top right of any detail page to return. Sheet 10 has 13 fillable text fields for a dated inspection copy. Save the completed copy under a new name. Print in landscape on A3 or fit to available paper.
- **Harness_schedule.csv** — Each row represents one modeled conductor. Use the last column for continuity results. The two unused SBUS cavities, unordered motor phases and open relay paths are excluded.

## Reading the drawings

| Sheet | What to look for |
| --- | --- |
| 01 | Cable groups H01 through H06 and links to all nine detail sheets |
| 02 | Arrow forward, battery opening left. Arm letters, sockets, documented spin and inferred motor functions |
| 03 | Controller face and photographed port occupancy |
| 04 | H01 battery and ESC DC pairs. Arm labels on PDB pads identify destinations only |
| 05 | H02 POWER2 supply and sense cable. The PM02 input tap and monitored branch remain open |
| 06 | H03 I/O PWM cable and signal pairs. Pin 1 is the servo rail, so CH4 uses pin 5 |
| 07 | H04 X8R to PPM/SBUS RC on pins 1, 2 and 5 |
| 08 | H05 TELEM1 to SiK. Expected functions are shown by radio label. Verify the black wires individually |
| 09 | H06 annotated relay trace. The two supply sources, diode and contact wiring remain unresolved |
| 10 | Inspection record for sign-off and supporting references |

## What changed

The top view and output map from the first drawing now share the same hierarchy as the system and connector views from the test version. The December photos and team traces take precedence over the older POWER1 and OUT 1–4 entries. They show POWER2 populated and OUT 2–5 assigned to C, B, A and D respectively. The clockwise 1–4 artwork in the team prop diagram is separate from the standard ArduPilot Quad X motor numbering. The motor functions on sheet 02 still require aircraft readback.

The 7 December log associates the relay with GPIO 50, which maps to FMU CH1. The team DXF instead labels PWM 7. The drawing preserves that conflict and identifies what must be traced. The PDB-HEX guide shows one selectable Vx rail. The older two-rail diagram requires further evidence to identify both supplies.

## Scope of electrical checks

Sheets 04–08 use 20 connector or terminal-group symbols with 43 named point-to-point connections. Brackets identify the terminal. The symbols are passive harness endpoints. Internal paths through the controller, PDB, breakout and ESCs are outside this model. Each return conductor stays separate to preserve the wire list. The motor phase bundles and sheet 09 are editable reference graphics. No PCB artwork or footprints are required.

KiCad 10.0.8 exported the complete hierarchy and reported zero errors and zero warnings. All 43 two-ended nets matched the wire schedule. This checks connectivity as drawn. It cannot establish actual continuity, voltage, battery condition, motor rotation or flight readiness.

After edits, export all pages in color with the drawing sheet and background omitted. A fresh KiCad export includes the schematic hierarchy. The PDF return links and fillable fields were added after export. Update the wire schedule if a pin changes.

## Evidence

Team sources include the First and Test wiring drawings, Drone Wiring Conversation, Penguin Drone Project Overview, the build and autonomy logs, prop_orientation.png, electromagnet_wiring.png and the December reference photos cited on each drawing. Physical continuity has not been measured for this revision.

- [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports)
- [Matek PDB-HEX Quick Start Guide](https://www.mateksys.com/downloads/manual/PDB-HEX_Manual.pdf)
- [ArduPilot Pixhawk 6C battery monitoring and GPIOs](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html)
- [ArduPilot output functions and Quad X mapping](https://ardupilot.org/plane/docs/common-rcoutput-mapping.html)
- [University of Maryland drone lab battery safety](https://facilities.robotics.umd.edu/dronelab/safety/batteries.html)
