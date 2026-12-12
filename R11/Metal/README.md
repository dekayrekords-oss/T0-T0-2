# R11 parts and buying notes

Start with the [unpowered print trial](../Print/README.md). Reference USD prices checked December 12, 2026. These exclude shipping, tax, controllers outside the motors, supplies, cooling, safety hardware, sensors, fabrication, mounts, wires and connectors.

## Motors for one shared palm

| Axis | Exact variant | Gear ratio | Catalog torque used in comparison | List |
|---|---|---:|---:|---:|
| Shoulder | [RobStride RS04 manual](https://github.com/RobStride/Product_Information/blob/0291af58c431e41a5acc32768c5f3e6bb2cea0f1/Product%20Literature/CAN2.0/RS04/RS04User%20Manual260713.pdf) | 9∶1 | 35 N·m on 220 × 200 mm sink | $255 |
| Elbow | [RS06 manual](https://github.com/RobStride/Product_Information/blob/0291af58c431e41a5acc32768c5f3e6bb2cea0f1/Product%20Literature/CAN2.0/RS06/RS06User%20Manual260713.pdf) | 9∶1 | 11 N·m on 130 × 160 mm sink | $210 |
| Wrist | [RS00 manual](https://github.com/RobStride/Product_Information/blob/0291af58c431e41a5acc32768c5f3e6bb2cea0f1/Product%20Literature/CAN2.0/RS00/RS00User%20Manual260713.pdf) | 10∶1 | 5 N·m on 90 × 85 mm sink | $125 |
| Two jaws | [2 × Tower Pro MG996R 180° positional](https://torqpro.com/product/mg996r-robot-servo-180x-rotation/) | internal | No continuous grip rating assumed | $24.20 |

The three [RobStride list prices](https://robstride.com/) total **$590**. The [Tower Pro pair](https://torqpro.com/product/mg996r-robot-servo-180x-rotation/) at $12.10 each gives **$614.20** for one interchangeable jaw system. Three complete palms would bring the motor total to **$662.60**. Each extra palm also needs its own horns, pivots, inserts, camera and pressure-sensing hardware if equipped identically.

Match the [CAN 2.0 drawings](https://github.com/RobStride/Product_Information/tree/0291af58c431e41a5acc32768c5f3e6bb2cea0f1/Product%20Literature/CAN2.0) to the delivered motors. Each joint uses the motor’s internal encoder, drive and gearbox. Check winding, firmware, connector orientation, bolt pattern, usable thread depth and allowable radial, axial and overturning loads. The comparison torques use the listed heat sinks. Toto’s brackets have different cooling. None of those figures establishes a continuous hold inside the chest.

## Base through wrist

* [Plates](Plates.csv) lists ten main plates and two optional hook plates. The flat stock is 4.75 mm 6061-T6 aluminum. Measure any 3/16 in substitution and recalculate stacks. Use the matching DXFs at 1:1 with the fabricator’s compensation. The small holes may require drilling or finishing. Check dimensions against the purchased parts before ordering. [US Letter patterns](Patterns) include both legs of the angle. Print at actual size and verify the 100 mm reference and another orthogonal dimension.
* **04** uses 72 mm of [1 × 1 × ⅛ inch aluminum angle](https://allmetalsinc.com/products/aluminum-angle-1-x-1-x-1-8-grade-6061). Drill two Ø5.6 holes per leg at 11 and 62 mm from the same end. Centers are 15.05 mm from the outside heel on the upright and 14 mm on the base. Check the inside fillet for head and tool access.
* **03** uses four spacers, 10 long × 10 OD × 5.4 ID. **Q** uses four crush sleeves, 8.4 long × 8 OD × 5.7 ID in Ø8.5 lower-ring holes. Match finished lengths to measured thickness. All dimensions in mm. The mock mounting ring has no validated structural load rating. Use an independent rigid support for trials.
* [Core screws](Fasteners.csv) plus 12 standard M5 nuts cover the principal joints. The shoulder uses nine M5 × 14 socket heads, at most Ø8.5 × 5 mm. Adjacent centers are only 9.32 mm apart. The other button heads are modeled at most Ø5.7 × 1.65 for M3, Ø7.6 × 2.2 for M4 and Ø9.5 × 2.75 for M5. Allow for washers or taller locking nuts before ordering. The final two columns show nominal penetration and available depth for tapped holes, or projection before the nut and space allowance for through bolts. Confirm useful threads, grade, retention and torque with the supplier.
* **09** stays on the wrist with six M3 × 8 bolts on a 27 mm pitch circle. Add a retained Ø4 × 9 locator. Two M4 × 12 button heads on 20 mm centers pass through 09 into the removable printed tool. The six millimetre-long M4 inserts are modeled at Ø6 OD in Ø6.05 holes and set flush at the mating face. Check actual engagement and bottom clearance. The nominal bore is a bonding envelope. A press or heat-set insert needs its own measured pilot and proof test. Never use an unretained insert or loose locator.

## Palm and jaw kit

Choose one screw sheet per set — [small](Small_screws.csv), [medium](Medium_screws.csv) or [large](Large_screws.csv). The following items supplement the schedules. Reuse the common palm components when swapping just the fingers.

| Qty | Component | Fit details |
|---:|---|---|
| 2 | [MG996R body reference](https://towerpro.com.tw/product/mg996R/) | Positional, 40.7 × 19.7 × 42.9 mm nominal. The model assumes 48 × 10 mm ear centers and spline at 10 mm from the end. Gauge your sample. |
| 2 | Metal disc horns with original center screws | Assumed 25T, Ø21 disc, M3 taps on 15 mm centers. Match spline, hole clocking, face height and thread depth to the sample. |
| 12 | M2 × 6 screws and matching 4 mm M2 inserts | Eight servo ears and four camera standoffs. Modeled Ø3.38 OD in Ø3.45 sockets. Confirm retention or adjust the pilot for the actual insert. |
| 2 + 4 | Pivot sleeves | 4.4 OD × 3.1 ID, two 25.35 mm long at outer followers and four 5.30 mm at the carriers. Precision-cut thin tubing or turn to fit. Verify end play against the installed stack. |
| 6 | M3 nuts with engineered retention | Measure corners and nut thickness. Simplified cylindrical envelopes in the hand may understate actual nut clearance. |
| 2 | [Interlink FSR 400 Short](https://www.interlinkelectronics.com/products/fsr-400-short) | One per pad, matched load button, flex-tail relief and external readout. Repeat for each prebuilt set. |
| 1 | [ELP IMX415 4K USB module](https://www.elpcctv.com/4k-sony-imx415-camera-module-usb-20-with-100-degree-no-distortion-lens-for-biometric-scanning-p-267.html) | 38 mm board envelope with assumed 32 mm square mounting pattern. Verify lens protrusion, USB exit, heat and optical field on the selected revision. |

The horn screws in the schedule are M3 × 7. Check measured penetration and head diameter. A different horn may require a revised drive link. Keep the positional servos on a separately regulated low-voltage supply sized for simultaneous transients within the actual servo specification. Never connect these to the RobStride 48 V bus. A protected power supply, isolated shutdown, regenerative energy management, CAN wiring, strain relief and current protection are still engineering work.

## Other tools

* [Camera](Camera_screws.csv) — Add a ¼-20 UNC camera screw. The model uses 12 mm under head through 7 mm of deck and 1.5 mm of mat, leaving 3.5 mm before mat compression. Match the camera maker’s permissible penetration. Add a secondary strap.
* [MagSafe](Phone_screws.csv) — The [Apple A2140 drawing](https://developer.apple.com/download/files/accessories/dimensional-drawings/apple-magsafe-charger.pdf) gives Ø55.9 × 5.3 mm. The printed pocket is Ø56.7 × 5 mm. Allow for the retention layer and cable exit. Supply an independent phone-case tether. The illustrative cord is Ø2.2 mm through a Ø6.8 eye with a case loop outside the 78 × 160 × 9 mm phone block. Match the loop to your actual case. Newer pucks can differ.
* [Tablet](Tablet_screws.csv) — The [bare iPad Air 5](https://support.apple.com/en-us/111887) is 247.6 × 178.5 × 6.1 mm in landscape. Cut one 20 × 20 × 1.5 mm aluminum square tube to **890.93 mm**. From its lower end mark **14, 44, 684.93, 708.93, 852.93 and 876.93 mm** on the side centerline. Drill Ø4.5 through both walls across the robot’s left-right axis after checking the real clip spacing. Add six M4 nuts to the six M4 × 35 bolts. Avoid crushing the tube. Fit liners, a strap and an independent tether. The printed lips do not prevent side slip by themselves. Verify the entire setup with a supported inert gauge.
* [Metal hook](Hook_screws.csv) — Use the two HOOK plates, two M4 × 14 through bolts with nuts at the wrist and two M3 × 14 with nuts at the keeper. No printed insert carries the bar. This tool is for analyzing a captive bar at close reach. Do not lift with printed stand-ins.

## Unresolved custom parts

Three independent Hall pickups and three Ø4 × 2 targets need measured trigger ranges, shielding and secure retention. The steel collar, reaction lugs, spring spaces, release cables and lined bands are layout models. They require mechanical design, selection and independent testing before manufacture. The [calibration notes](../control/README.md) list the outstanding brake and support checks. No off-the-shelf brake has been qualified.
