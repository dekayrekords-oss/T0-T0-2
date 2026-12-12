# T0-T0 2 • R11 build guide

[Configuration BOM](BOM.csv) · [Print quantities](R11/Print/Index.csv) · [Grouped estimates](PRINT_GROUPS.csv) · [Step-by-step assembly](R11/Print/README.md) · [Body references](BODY_INDEX.csv)

**Build target** — One supported, unpowered arm with a single removable palm and one jaw size. The chassis trial and other tools are optional. The servo stand-ins and printed plates are disposable gauges. Use an independent bench fixture and lightweight dummy loads throughout.

## Pick one configuration

The [BOM](BOM.csv) has a **Selection** column. Filter it as follows. Within a selection, a print, a purchased item and its screw schedule can appear on different rows. Use the quantity column once, including for filenames with x2 and x4.

| Build | Include | Leave out |
| --- | --- | --- |
| First bench arm | Arm stand-ins, Mock plates, Arm | Arm stock, chest, tools |
| Add a hand | Jaw stand-ins, Palm, **one** of Small, Medium or Large | Other sizes and Palm equipment |
| Try the enclosure | Chest replacements and the existing donor detailed below | Superseded R9 versions of those seven parts |
| Inspect a device carrier | Camera, Phone or Tablet, one group at a time | Palm assembly and all other tools |
| Inspect the keeper | Hook, including the two plastic patterns | Hook stock, unless preparing metal drawings |
| Compare purchased equipment | Arm stock replaces the corresponding stand-ins and mock plates. Palm equipment replaces the jaw and camera dummies. | Duplicate spacers, motors or inserts |

The **Gauges** group is separate from installed components. Start with the horn and servo-ear gauges. Reserve the clocking bridge for the bare arm. Position reference components are optional fit studies. The screw schedule contains a shoulder lug bolt for the unfinished lock concept. Bag that separately and leave it off the basic mock-up.

### What to print for the large hand

| Group | Files | Pieces | Profile estimate |
| --- | ---: | ---: | ---: |
| Arm and jaw stand-ins | 12 | 20 | 348.4 g |
| Mock plates without hook | 10 | 10 | 148.7 g |
| Common palm | 1 | 1 | 70.6 g |
| Large jaw pair | 8 | 10 | 51.5 g |
| **Total excluding gauges and chassis** | **31** | **41** | **619.2 g** |

The supplied single-job profile totals about **16 h 03 min** for those 41 pieces. These numbers are based on the PLA slice record. Re-slice for your machine and the intended flexible materials. The 67-file catalogue includes all alternatives. Printing it all would yield 81 pieces.

## Build sequence

1. **Prepare the bench.** Gather calipers, hex drivers, a square, small clamps, a deburring tool, independent supports and inert size gauges. Keep the robot, tools and supplies unpowered. Check millimetres at 100% scale. Compare the [servo, horn and bridge gauges](R11/Print/06_precision/) with the actual samples before printing the large pieces.
2. **Sort hardware.** Use the [core schedule](R11/Metal/Fasteners.csv) for sizes and head styles. Bag Q, A through H and the dummy pivots separately. Gather the 12 M5 nuts and Ø4 × 9 locator. The [plate list](R11/Metal/Plates.csv) has ten main profiles and two optional hook plates. The 04 angle has separate [leg patterns](R11/Metal/Patterns/). Do not count a dummy pivot as drive hardware.
3. **Build from the fixed end.** Follow [Make the arm first](R11/Print/README.md#make-the-arm-first) for orientation and assembly order. Fit Q and the crush sleeves, the 04 angle, shoulder case, 01/02 plates and columns. Add the elbow case to 06, then 05 and the shoulder flange. Fit the wrist to 08 before stacking both 07 rings at the elbow. Mount 09 and its retained locator. Keep each moving flange free, with stationary cases secured. Check the [open view](previews/Arm.stl).
4. **Fit one palm.** Follow the [palm assembly](R11/Print/README.md#one-palm-three-sizes). Sort the two long and four short sleeves. Use one drive and one follower per side. Add matching carriers, buttons and pads. Fit the vision dummy and two dummy sensor films. The modeled openings are 48, 88 and 134 mm for Small, Medium and Large. Use light gauges only. Check the 3 mm minimum spacing, pad alignment and the camera sightline.
5. **Check the interface.** Use one pair of K_change screws per mounted tool, with the matching inserts. Confirm the locator seats and the tips do not bottom out. The hook uses through hardware instead. Follow [tool removal](R11/Print/README.md#changing-the-whole-tool) and support each component independently. Check the [device-specific hardware notes](R11/Metal/README.md#other-tools) before fitting any gauge.
6. **Trial the donor chest.** The [body index](BODY_INDEX.csv) maps all 264 body and shutter objects visible in the viewer. These include installed hardware and reference geometry. Replace the seven marked components with [03_chest](R11/Print/03_chest/). Preserve each original separately. Compare the donor aperture, mounting ring, shutter path and cable exits before fitting the arm. Remove camera, phone, tablet and hook carriers before folding. Use the [folded preview](previews/Folded.stl) with the large jaws closed. Stop on any interference.
7. **Record the result.** Check fastener access, free rotation, end play, retained sleeves and the shutter gap. Compare measurements with the [clearance study](R11/review/Clearance.txt). The modeled minimum near the front plate is 1.95 mm. A sampled CAD gap cannot establish real clearance under deflection.

## Files and remaining engineering

- [Offline viewer](R11/Toto.html) includes its own geometry. Download the HTML file and open it locally. Select **In chest**, **Arm** or **Tool**, then drag the slider to inspect the sequence.
- [Full STEP assemblies](R11/CAD/Assemblies/) and [metal fabrication notes](R11/Metal/README.md) are the references for actual dimensions. The lightweight previews are for viewing only.
- Run `python3 R11/control/test_precision.py` from the repository root for the offline calculations. See [control assumptions](R11/control/README.md) and [generator requirements](R11/src/README.md) before regenerating. Rebuilding the visual motor models needs separate RS04, RS06 and RS00 reference inputs.
- The donor base, an independent support, dummy films, retention materials and measuring equipment are external to the print set. Allow for these separately. The [lock concepts](R11/control/README.md) lack validated release and holding hardware. Cooling, wiring, power distribution, protective devices, control electronics, final sensing, firmware and physical load tests remain open. There is no qualified powered build or lifting rating.
