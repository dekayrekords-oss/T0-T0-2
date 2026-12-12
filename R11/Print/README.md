# First assembly • Supported dry fit

Start with [quantities and print times](Index.csv). Units are millimetres. Use **100% scale**. Keep the bench assembly mechanically supported, isolated from power and unloaded. Keep the battery and donor chassis away from machining. The thin printed plates and dummies are disposable fit gauges.

## Shortest path to a useful check

1. Print the [servo ear gauge](06_precision/Servo_ear_check.stl) and [horn gauge](06_precision/Horn_check.stl) first. Try the actual sample servo through the window. Align both pairs of ears and check how the shaft lines up. The horn pattern uses two M3 holes 15 mm apart with a central relief. Servo copies differ. Correct any mismatch before making a palm.
2. Check the shoulder stack with [S04 disc](00_dummies/S04_disc.stl), [05 index](01_fit/05_index_4.75mm.stl) and [06 upper link](01_fit/06_humerus_4.75mm.stl). Nine M5 socket heads need to fit side by side. Leave the three larger pin reliefs clear.
3. For a complete dry fold print [00 dummies](00_dummies), [01 fit](01_fit) except the two HOOK pieces, the common [palm](04_palm/10_twin_servo_palm.stl), and the **Large** set in [04 palm](04_palm). Include two of each x2 part and four of each x4 part. Keep the diagonal orientation of 08. Only print extra jaw sizes and device parts when needed. [Metal stock and the screw list](../Metal/README.md) identify the purchased equivalents.
4. For the full chest trial compare the [seven changed parts](03_chest) against the donor first. The flank panels alone use about 1.1 kg in the test profile. A successful dry fold outside the robot does not establish clearances in the robot.

[Slice record](../review/Fit.txt) used Bambu X1 Carbon, a 0.4 mm nozzle, 0.20 Standard, PLA Basic and automatic supports, one file per job. For final fit trials replace the rigid preview material with compliant TPU for the pad faces, tablet liners and camera mat. Tune the thin faces and clear the slots. Inspect each preview for bridges, trapped support, layer adhesion, warp and first-layer distortion. No job has been sent to a printer.

## Make the arm first

The [arm view](../review/arm.png) shows the alternating output faces. Dry-fit with finger pressure. Clear swarf and support from every counterbore. Where a dummy uses a pilot, prepare the thread in a separate supported part. Reject cracked or binding samples. Never tap a purchased motor.

| Stand-in | Rotating face | Fixed face | Temporary M4 center pivot |
|---|---|---|---|
| S04 | 9 × M5 | 10 × M4 on rear ledge | 50 mm |
| E06 | 6 × M4 | 8 × M3 on front rim | 45 mm |
| W00 | 6 × M3 | 4 × M3 behind | 50 mm |

Set the disc in its matching recess. Use an M4 button head through the disc and one ordinary M4 nut in the rear Ø12 recess. Allow free rotation with minimal end play. The nominal recess allows 0.3 mm behind the disc. Shim to the modeled flange height if necessary. Only the plastic dummies take this center pivot.

1. **Base** — Put Q_15 above and Q_16 below the left lower ring. Fit the four crush sleeves through the ring. Fit Q_anchor from above with nuts underneath. Join the horizontal leg of 04 to Q_15 with the Q_foot pair and the upright leg to 02 with C_angle. Fit 01 to the S04 rear ledge with the ten B screws before adding 02. Use the four 03 columns and A bolts with nuts. Leave the connector opening accessible.
2. **Upper link** — Insert E06 through the end of 06 from behind and fix the stationary rim with the eight E screws. Place 05 between 06 and the S04 output, align the pin reliefs and install the nine D screws. Check that no heads touch.
3. **Forearm** — Mount the back of W00 to 08 with the four G screws before fitting the elbow. Stack both 07 rings between the elbow output and 08. Pass the six F screws through 08 and both rings. Confirm only the inner flange drives the forearm.
4. **Wrist** — Leave 09 on the W00 output with the six H screws. Place the Ø4 × 9 locator flush to the exposed face of 09 so it projects 4.25 mm into the tool. The Ø4.2 hole in the gauge needs temporary retention. Use an engineered captive fit in metal. Check the [bare arm with the removable zero fixture](../review/jig.png) before mounting the palm. Remove the fixture before any motion.
5. **Chest** — Support the folded assembly as in the [park view](../review/fold.png). Keep the shutter open. Set the three link directions to 163°, 23.5° and 223° measured from vertical toward the front. Verify the old tray, rack and clean lever are clear and have independent relocation plans. Check the actual leads, connector backs, turn radii and fastener heads throughout the movement. Check the tool screw at the lip especially. The sampled nominal margin is only 1.95 mm. A gap consumed by printer error, sag or wiring is a failed fit. Close the shutter by hand only after an empty arm is fully home, with fingers outside the swept volume. Never force it.

## One palm, three sizes

![Drives and parallel fingers](../review/hand.png)

1. The palm is a one-piece vented servo enclosure. Feed each lead through its rear slot. Slide each servo in from the output face with its spline toward the camera end. Seat both sets of ears on the bosses. Fit four M2 × 6 screws per servo to matched inserts. Dry samples can be shimmed or temporarily restrained. Check insert fit and the bottom of every screw bore first.
2. For the dry model, use the two MG996R fit blocks and matching discs. Prepare M3 threads in the plastic boss and the two disc pilots. An M3 × 10 through each disc center acts as the dummy pivot. Check it turns without bottoming. For a purchased servo use its matching metal horn and original retaining screw. Index the pair from measured neutral and endpoints. Do not force a geared servo around by hand.
3. Choose one complete size. Put one drive link on each inner horn with two M3 × 7 screws. Put one follower over each outer long sleeve with an M3 × 30 pivot. Fit left and right carriers with the pad seats facing each other. Use four short sleeves and M3 × 14 pivots. The nut should bear on the sleeve and leave the link free. Check end play, flatness and free motion across the entire gap range. No thread should serve as the running bearing.
4. Fit one force sensor under each pad center. Place the floating button over the active disc and lead the tail through the channel. Retain the elastomer at the two raised margins with removable compatible adhesive, keeping adhesive off the sensing area. Use a 0.48 mm dummy film in place of the sensor for the fit trial. Check both tails through a full sweep with a strain-relieved service loop. Check sensor response when an object touches the edge as well as the center.
5. Put the 38 mm vision board or dummy over the four standoffs, lens toward the work. The 32 mm square hole pattern is provisional. Fit four matched M2 inserts into the Ø3.45 standoff sockets. Ensure the extra 0.4 mm of threaded tip clears the pilot below each insert. Check the purchased board and insert on a coupon first. Keep USB leads clear of the followers.
6. Use rigid lightweight gauges. Check 3 mm minimum spacing and respective 48, 88 and 134 mm openings. The large fingers translate inward and forward as they close. A 125 mm flat object consumes all but 4.5 mm per side. Verify alignment, the lens and pad contact before any force test.

**Changing size cheaply** — Unplug and remove the palm as described below. Remove the four horn screws and two long pivots. Lift off the matched carriers with their drive and follower links. Reuse the palm, servo pair and camera. Disconnect the pad sensors without pulling their tails. Fit another matched set and repeat the alignment and force checks. For two-screw changes between ready-made hands, duplicate the entire palm and electronics for each size.

## Changing the whole tool

Support both the arm and tool independently with the shutter fully open. Disconnect power, device leads, signal connectors and any external restraints only after their load has been taken by the support. Keep the device secured. Remove the two K_change M4 × 12 screws, leaving the six H screws in place. The hook uses two M4 × 14 and nuts instead. Move the tool **7 mm away from the back of plate 09** along the locator axis, then **62 mm toward the tool end**. In the tool frame these are −X then +Z. Reverse to install. Confirm both mounting faces seat fully and the pin engages. The sampled path assumes free external space and independent support. Check hand and driver access on the bench.

* [Camera](../review/camera.png) — Fit the mat over the deck. Check actual socket depth and under-head length before offering the ¼-20 thumb screw from below. Fit a secondary retaining strap through both slots.
* [Phone](../review/phone.png) — Secure the puck in the recess with compatible removable retention, pass its lead through the side outlet and strain-relieve it through the twin holes. Fit a real lanyard through the enlarged outboard eye and a structural phone-case loop. Check it restrains a dummy when the magnet releases, independent of the charging cable.
* [Tablet](../review/tablet.png) — Support the mast in a stand. Fit the lower socket and base clip using the [tube schedule](../Metal/README.md). Add liners, an inert Air 5 gauge and the cap. Fit both cap bolts and an independent retention strap through the slots to prevent lateral escape. Verify glass and button clearance. The mast is removable. Do not lower it into the shutter or use a live tablet for tests.
* [Hook](../review/hook.png) — On the bench, seat a loose Ø8 gauge bar in the throat and hand-fit the transverse keeper with both M3 screws and nuts. Remove the gauge and refit the keeper before the empty fold test. The keeper is manual. No load is approved.
