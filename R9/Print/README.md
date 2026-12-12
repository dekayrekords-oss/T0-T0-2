# Toto R9 | Start at the bench

This is a **dry assembly kit**. It is intended for checking the actual printer, motor, cable, shaft and torso before committing to a load-bearing mechanism. Keep the arm supported and the power disconnected. The prototype has no established working load. Keep people, the real tablet and heavy objects out of the test area.

![Shoulder motor and its two side bolts](../Atlas/review/shoulder.png)

[Shoulder assembly](01_Shoulder_motor.step) · [Wrist and hand](03_Wrist_and_hand.step) · [Motor case](04_Enclosure.step) · [Camera carrier](07_Camera.step) · [Part sizes](trays.csv)

## First five prints

Use millimetres and 100% scale. Start with a 0.4 mm nozzle and a 0.16–0.20 mm layer for rigid fit parts. Inspect the teeth and small bores in the slice preview. Adjust hole compensation on the coupons before printing a large part. Remove all support before assessing motion. No material, layer direction or wall count in this package has been qualified for lifting.

1. [Servo profile](00_First/servo_profile.stl) checks the 25.3 × 46.04 mm opening over the motor body. Confirm tabs, plug, spline and leads separately.
2. [Wrist bearing coupon](00_First/wrist_18mm_bearing_ladder.stl) has Ø18.00, 18.15 and 18.30 mm pockets. Count the small marks. A bearing should seat squarely without cracking the coupon or pinching the inner race.
3. [Shaft and lock pin](00_First/pin_4_and_shaft_12.stl) checks the printer against the two diameters.
4. Try the [20.4 mm socket](00_First/tube_20_4.stl) over the real 20 mm post. Use the [20.6 mm coupon](00_First/tube_20_6.stl) to diagnose a tight print. The saddle model uses 20.4.
5. Test the [vented cover](04_Gripper/29_drive_plate.stl) against the [case](04_Gripper/29_motor_saddle.stl). Check that the wire can leave through the side without rubbing on the moving hand.

## Assemble the shoulder

- Match [51 cradle](01_Shoulder/51_cradle.stl), [81 carrier](01_Shoulder/81_carrier.stl) and [81 foot](01_Shoulder/81_clamp_foot.stl) to the STEP. The carrier in this folder has two finished band channels cut through the nominal block shown in the overall assembly. Clear these 3.7 × 0.95 mm passages before offering up the servo. Inspect the thin wall above each channel.
- Insert the two 6 × 12 × 4 mm bearing samples in the opposing cheeks. Slide a Ø6 rod through by hand. Position the carrier on the underside of the yoke. Two M3 × 12 side screws enter the printed carrier through Ø3.4 holes on 27.5 mm centers. The cradle has Ø2.5 pilots. Trial-tap M3 in scrap first. Verify purchase and actual depth. The metal joint needs an engineered threaded connection.
- Seat the motor under the carrier with the output facing the small gears. Feed two thin bands through the transverse channels and around the removable lower foot. Use flexible test strips up to 3.2 × 0.35 mm. Keep their closures away from gears and the turning frame. The dark strips in CAD show routing. Positive, torque-rated retention remains unresolved.
- Slip the two module 1, 20-tooth samples on their respective axes for a hand check. Their center distance is 20.18 mm. The orange driver faces the motor. Check the nearest side of the portal over the full turn. Nominal radial clearance falls to **0.215 mm**. Stop on contact. Do not power these exposed gears.
- [01 arch bridge](01_Shoulder/01_arch_bridge.stl) uses four M4 bulkhead points plus two upward M4 arch points. Load the four hex nuts into their side pockets before fitting the bridge. Verify tool access with the bare torso first.

![Hand-turned worm demonstrator](../Atlas/review/geartest.png)

## Try the reduction without the arm

From [06 Gear trials](06_Gear_trials), print the bench stand, single-start worm, 30-tooth wheel and both dummy pins. Drop the worm between the short cheeks first and slide the small pin through. Center the wheel between the tall cheeks and slide in the larger pin. Turn the **worm itself** with your fingers. The pins are loose journals. Mark one tooth and look for one wheel revolution per 30 worm revolutions. Check for skipping, rubbing and tight spots in both directions. [Mesh checks](gear_fit.txt) cover 73 angular positions plus contact on both flanks.

The stand is a separate low-force demonstration at 23 mm centers. Its teeth extend past the pitch cylinders in the shoulder assembly. It has no thrust retainers or keyed hubs. Do not install this pair as an arm gearbox.

## Service the hand

![Motor, shell, vented lid and two screws](../Atlas/review/exploded.png)

1. Support the loose hand. Remove any display saddle. Disconnect the motor and remove the drive pack from the palm. Remove the pinion and spline adapter before extracting the motor.
2. Undo two low-head M2 × 6 screws. Lift the white vented plate straight off. The motor slides out through that side. Check the actual screw heads against the recesses. The model uses Ø3.2 × 1.17 mm heads. The lower head must remain below the outside face.
3. Slide the motor into the housing, keep the lead in the notch and replace the cover. Dry fit the 18T driver and the sector. The nominal reduction is 6:1. Check the entire 33° jaw motion and both cable clearances by hand. Select just one matching shoe pair in [05 Shoes](05_Shoes).
4. For the can tool, use [10 Can](10_Can). Remove the slotted outer gear plate and racks to reach the new inner face lid. Four M2 × 8 samples hold that lid. The rear enclosure has its own four mounting points. Confirm all actual head sizes and engagement on the bench.

## Print plan and purchased parts

[122 individual STLs](trays.csv) fit a nominal 220 × 220 × 250 mm volume before supports and brim. Print separately. The front frame stands 243.5 mm high. The large side dock is diagonal and needs support. The Air 5 cradle is split into two halves. Use flexible material or test liners for the caps and pads. Thin trim and the rolling shutter web are sheet items. The study includes alternative shoes, optional docks and test pieces. The file count is not a build quantity.

| Part to check | Quantity and source | Fit consideration |
|---|---|---|
| 12 V STS3215-C018 | One for the shoulder, one for the active hand. [Motor drawing and ratings](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf) | Check case and connector before buying multiples. Output adapters still need positive retention. |
| 12 mm wrist stock | One [precision steel blank](https://www.servocity.com/12mm-x-100mm-stainless-steel-precision-shafting/) | Modeled span 38.05 mm. Resolve end retention before cutting. Two [6701ZZ bearings](https://bearingsdirect.com/6701-zz-ball-bearing-12x18x4-shielded-61701-2z/) have 12 × 18 × 4 mm nominal size. |
| Worm support trial | Two [MR126ZZ](https://bearingsdirect.com/mr126-zz-mini-ball-bearing-6x12x4-shielded-r1260zz/) and [Ø6 shaft](https://www.mcmaster.com/products/metric-steel-precision-shafts/) | Radial fit only. Worm thrust support still required. |
| Side straps | One each of [upper](Stock/upper_3mm.dxf) and [forearm](Stock/forearm_3mm.dxf) | 3 mm flat aluminum. Check the supplier's actual thickness and hole accuracy before ordering. [Cut sheet example](https://sendcutsend.com/materials/6061-aluminum/). |
| Display post | One [20 × 20 × 1.5 mm aluminum square tube](https://shop.amco-metals.com/en/aluminium/profiles/square-tube/en-aw-6060/t66/20x20x1.5x6000mm/3170100001/) | 511 mm nominal cut. Deburr first. Verify actual corner radii against the gauge. |
| Shutter | [Exposed outline](Stock/shutter_exposed.dxf) | 0.45 mm flexible web. Add attachment length only after checking roll diameter. |
| Fasteners | M2, M3 and M4 samples plus matching nuts | Check recesses, tool clearance and thread depth individually. Nominal thread solids are simplified. |

The shafts, bearings, motors, real reducers, brake, electrical sensors, camera, wiring, spring system and rated retention hardware are separate from the printable shells. The overall robot still requires custom interfaces. No complete off-the-shelf bill of materials is implied.
