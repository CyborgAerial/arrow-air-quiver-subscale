# Arrow Air Quiver — Subscale

**A 2/3-scale build of the open-source Arrow Air Quiver quadcopter platform.**

This repository holds the build files for a 2/3-scale (0.667) version of the
[Arrow Air Quiver](https://github.com/Arrow-air/project-quiver): 3D-print files,
CNC G-code, STEP CAD, Fusion 360 scaling scripts, and QGroundControl parameters.
The full-size design is developed by [Arrow Air](https://arrowair.com) and
released under the CERN Open Hardware Licence; this subscale is a derivative
build of that design.

## Key Features

- **2/3-scale airframe** — Plates scaled 300 × 300 → 200 × 200 mm in X and Y only; thickness is **not** scaled (1111/1112 are 2 mm G10, 1113 stays 4 mm aluminum)
- **20 mm arm tubes** — 20 mm OD × 240 mm with 20 mm folding clamps; scale set by the 20 mm tube / 30 mm arm tube ratio
- **Full-size fasteners and COTS** — M3 fasteners, hinge (GN 237-30-30), latch, and quick-release pockets stay at full-size pitch; COTS parts (clamps, gear adapters, latches, QR plates) are not scaled
- **12-inch tri-blade props** — Clear at 2/3 with ~80 mm gap on a 544 mm diagonal
- **3D-printable enclosure** — Bambu X1C (256 mm cube, PETG-CF, 6 walls); scaled enclosure is 220.1 × 212.8 × 60.7 mm
- **CNC-ready plates** — G-code for the Genmitsu 4040 Pro Max (400 × 400 × 78 mm travel); 2 mm G10 is the 4040 job
- **ArduPilot / QGroundControl** — [Parameter history and flight-log comparisons](src/params/README.md). These aircraft-specific exports are for reference, not direct installation.

## Documentation

| Resource | Description |
|----------|-------------|
| [Fusion 360 handoff](src/fusion360/README.md) | Scale rules, shop notes, and the step-by-step Fusion 360 workflow |
| [Tarot TL68B53 motor mount](src/mechanical/TL68B53.md) | 20 mm arm mount candidate, sourcing and fit checks for the BrotherHobby 3515 |
| [Printable 20 mm motor and frame mounts](src/printing/printables-250109/) | Anton’s STL files and model PDF for fit evaluation (CC BY 4.0) |
| [Flight-test manual, Revision 1.4](src/flight-test/rev-1.4/) | Engineering review of flight logs 18–24 with evidence CSVs and the independent raw-log audit scripts |
| [Full-size Quiver docs](https://arrowair.com/docs/quiver) | Platform overview, capabilities, and roadmap for the original design |
| [Original repository](https://github.com/Arrow-air/project-quiver) | Full-size CAD, PCB, and manufacturing sources |

## Repository Structure

```
arrow-air-quiver-subscale/
├── src/
│   ├── printing/            # 3D print files (STL/3MF) for the Bambu X1C
│   ├── manufacturing/       # CNC G-code for the Genmitsu 4040 Pro Max
│   ├── mechanical/          # STEP CAD: plates, enclosures, battery walls
│   ├── fusion360/           # Fusion 360 scaling scripts + source STEPs
│   ├── params/              # QGroundControl exports, history and archive
│   └── flight-test/         # Flight-test manual, evidence CSVs and audit scripts
```

### CAD

The source STEP files (1111, 1112, 1113) live in
[`src/fusion360/source-step/`](src/fusion360/source-step/). The
[`quiver_plate_xy_scale`](src/fusion360/scripts/quiver_plate_xy_scale.py)
Fusion 360 script scales a plate **X = 2/3, Y = 2/3, Z = 1** about its center —
thickness and hole diameters are restored by hand per the
[handoff notes](src/fusion360/README.md). Do **not** uniform-scale: that shrinks
thickness and every hole.

## Getting Started

**Want to build one?** Start with the
[Fusion 360 handoff](src/fusion360/README.md) for the scale rules and shop
notes, then the print and CNC files in `src/`.

**Want the full-size design?** See the
[original Project Quiver repository](https://github.com/Arrow-air/project-quiver).

## Contributing

This is a personal build of the open-source Quiver design. Corrections to the
build files, improved G-code, and documentation fixes are welcome — see
[CONTRIBUTING.md](CONTRIBUTING.md). For the full-size platform, contribute to
the [original repository](https://github.com/Arrow-air/project-quiver).

## License

[CERN Open Hardware Licence Version 2 - Strongly Reciprocal (CERN-OHL-S)](LICENSE)

Exception: [Anton’s 20 mm mounts](src/printing/printables-250109/) are distributed separately under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
