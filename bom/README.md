# Quiver Subscale bill of materials

**Working list, not a purchasing document.** It records what the repository's design files,
scale rules and flight logs establish about the aircraft as built, and marks everything else
as an open point. No quantities, part numbers or prices have been guessed.

Machine-readable copy: [`subscale-bom.csv`](subscale-bom.csv) (26 lines, 21 with open points;
it also lists the repository file or document behind each line).

How to read the **Basis** column:

- **Confirmed in flight logs** — identified from the DataFlash logs of flights 17–24.
- **Reported by builder** — stated in the flight-test manual; not verifiable from logs.
- **Design file / Scale rules** — a part defined by CAD in this repository or by the
  [Fusion 360 handoff](../src/fusion360/README.md); says nothing about quantity fitted.
- **Candidate** — documented for evaluation; fit not verified.

### Airframe

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| 1111 | Upper plate | 200 x 200 mm, 2 mm G10, CNC routed | 1 | Design file | — |
| 1112 | Middle plate | 200 x 200 mm, 2 mm G10, CNC routed | 1 | Design file | — |
| 1113 | Lower plate | 200 x 200 mm; scale rules call for 4 mm aluminium, CNC program in this repository is 2 mm G10 | 1 | Design file | Confirm installed material and thickness |
| 1211 | Beam (CW long) | Printed; scaled to 0.667 | TBC | Design file | Confirm quantity and whether a CCW or short variant is also used |
| 1221 | Battery wall | Scaled to 0.667 | TBC | Design file | Confirm quantity, material and process |
| 2411 | Main enclosure | 220.1 x 212.8 x 60.7 mm, PETG-CF, 6 walls, Bambu X1C | 1 | Design file | — |
| 2412 | Enclosure top cap | PETG-CF print | 1 | Design file | — |
| ARM | Arm tube | Carbon tube, 20 mm OD x 240 mm | 4 | Scale rules | Confirm wall thickness and supplier |
| 1411 | Folding arm clamp | 20 mm, purchased part, not scaled | TBC | Scale rules | Confirm part number and quantity |
| MM | Motor mount | Tarot TL68B53 for 20 mm tube (18.5 g each), or printed 20 mm mounts | 4 | Candidate - fit not verified in this repository | Confirm which mount is installed |

### Landing gear

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| 1330 | Landing gear mount | Variants for 17 mm and 20 mm tube | TBC | Design file | Confirm installed variant and quantity |
| 1340 | Tube joint | Variants for 17.5 mm and 20 mm tube | TBC | Design file | Confirm installed variant, quantity and leg tube size |

### Hardware

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| HW1 | Enclosure hinge | GN 237-30-30, full-size part | TBC | Scale rules | Confirm quantity and whether fitted |
| HW2 | Latch and quick-release plates | Full-size purchased parts, not scaled | TBC | Scale rules | Confirm part numbers and quantity |
| HW3 | Fasteners | M3 | TBC | Scale rules | Lengths, head types and counts not documented |

### Propulsion

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| MOT | Motor | BrotherHobby Avenger 3515 V5, 680 KV | 4 | Reported by builder; Quad X confirmed in flight logs | — |
| PROP | Propeller | 12 x 5 x 3 tri-blade, 2 CW + 2 CCW | 4 | Reported by builder | Confirm brand and material |
| ESC | ESC | ReadytoSky 30 A, standard PWM input | 4 | Brand reported by builder; PWM output confirmed in flight logs | Exact model, rated input voltage and continuous current not documented |

### Avionics

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| FC | Flight controller | CubePilot CubeOrange, ArduCopter 4.6.3 (92b0cd78) | 1 | Confirmed in flight logs | Carrier board not documented |
| GPS | GNSS receiver and compass | DroneCAN, node 125; two compasses detected, one used for navigation | 1 | Confirmed in flight logs | Model not documented |
| RC | RC receiver | SBUS output | 1 | Protocol confirmed in flight logs | Receiver and transmitter model not documented |
| PM | Power module | Analog voltage and current sensing on CubeOrange pins 14 / 15 | 1 | Confirmed in flight logs | Model and current rating not documented; current reading is uncalibrated |
| TEL | Telemetry radio | MAVLink 2 on TELEM1 / TELEM2 | TBC | Serial ports configured in flight logs | Whether a radio is fitted, and which, is not documented |

### Power

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| BAT1 | Battery, baseline flights | Zeee 6S 9,000 mAh LiPo (Logs 18-23) | 1 | Reported by builder | Connector and C rating not documented |
| BAT2 | Battery, loaded flight | Tattu 10,000 mAh LiPo (Log 24); logged voltage consistent with 6S | 1 | Reported by builder | Confirm cell count, connector and C rating |

### Payload

| Item | Part | Specification | Qty | Basis | Open points |
|---|---|---|---:|---|---|
| PAY | Test weight | 1.0 lb dead weight (Log 24) | 1 | Reported by builder | Operational payload not yet defined |

## Reported weights

| Configuration | All-up weight | Flown in |
|---|---|---|
| Zeee 9,000 mAh pack, no payload | 6.78 lb (3.07 kg) | Logs 18–23 |
| Tattu 10,000 mAh pack + 1.0 lb test weight | 8.00 lb (3.63 kg) | Log 24 |

Both are the builder's figures. A per-part mass breakdown has not been recorded.

## Not scaled

Purchased parts keep their full-size dimensions: arm clamps, gear adapters, hinge, latch,
quick-release plates and M3 fasteners. See the [Fusion 360 handoff](../src/fusion360/README.md).

Related: [configuration history](../docs/configuration-history.md) ·
[flight-test manual, Revision 1.4](../src/flight-test/rev-1.4/)
