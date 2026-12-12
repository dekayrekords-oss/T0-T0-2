# Toto R11 • Folding arm and interchangeable tools

[Open the offline 3D viewer](Toto.html) · [Start the bench build](Print/README.md) · [Hardware & cost](Metal/README.md) · [Calibration & limits](control/README.md)

**Build stage — unpowered fit prototype.** Use the printed motor stand-ins, a supported bench and lightweight gauges. No powered motion, rated payload, positioning accuracy, drop protection or safe touchscreen use has been established.

![Three sets of parallel jaws on the shared palm design](review/line.png)

## What fits

The shoulder, elbow and wrist use RobStride RS04, RS06 and RS00 drives. They retain the R10 fixed 139 mm and 174 mm links and three pitch axes. Turning the base changes the working direction. There is no powered telescope, roll axis or lift column in this revision. One pair of standard MG996R positional servos operates all three jaw kits. The arm stays assembled when switching tools.

| Tool | Modeled geometry | Before closing the shutter |
|---|---|---|
| [Small](CAD/Assemblies/Small.step) | 3–48 mm gap, 40 mm flat and Ø32 mm round gauges | Empty and close to 3 mm |
| [Medium](CAD/Assemblies/Medium.step) | 3–88 mm gap, 80 mm flat and Ø66 mm round gauges | Empty and close to 3 mm |
| [Large](CAD/Assemblies/Large.step) | 3–134 mm gap, 125 mm flat and Ø90 mm round gauges | Empty and close to 3 mm |
| [Hook](CAD/Assemblies/Hook.step) | Metal frame and hand-installed keeper for a captive bar | Empty and secure keeper |
| [Camera](CAD/Assemblies/Camera.step) | ¼-20 deck with pad and strap slots | Remove entire deck |
| [Phone](CAD/Assemblies/Phone.step) | A2140 MagSafe recess, cord relief and case tether | Remove entire carrier |
| [iPad Air 5](CAD/Assemblies/Tablet.step) | 1,120 mm screen center on removable aluminum mast | Remove entire mast |

The large jaws leave 9 mm total opening margin around a centered 125 mm flat item. Size alone does not predict grip. The pad faces stay parallel and translate along an arc as the links rotate. The round tests place the cylinder center 5 mm toward the tips to clear the lens. Test friction, surface pressure and seating with sacrificial objects. A 125 mm sphere or cylinder has not been demonstrated.

## Inside the chest

![Large hand, folded with the arm](review/fold.png)

Select **Large** in the viewer, inspect the whole robot and move the slider back to park. Compare the [closed shell](review/closed.png) and [folded assembly STEP](CAD/Assemblies/Folded_large.step). All three closed grippers fit the **revised chest** in the sampled model. The seven [replacement meshes](Print/03_chest) retain Toto’s outer shape. This arrangement uses the vacated battery space and leaves out the old electronics tray, rear rack and clean-button lever. Relocation, cable routing and donor fit still need physical checks. Do not cut the stock robot based on this model.

* [Large](review/Large.txt), [medium](review/Medium.txt) and [small](review/Small.txt) each went through 326 positions against 277 surrounding components, including the shutter. [Bare](review/Bare.txt) used 326 including the turn to the display position and the [hook](review/Hook.txt) used 401. [Final interface checks](review/Final_sweep.txt) repeat the affected pairs after trimming the wrist tab. No sampled overlap exceeded 0.005 mm³. The test uses simplified actuator volumes and carriage geometry. Wiring, manufacturing variation and loaded flex are excluded.
* [Clearances](review/Clearance.txt) use a separate 131-position large-hand pass. At park the nearest chest part is 2.50 mm away and the shutter is 3.24 mm away. During deployment a tool screw passes the front plate by **1.95 mm**. These are sampled nominal values. Verify the real screw head, cable loop and door sag before accepting that margin.
* [Fit checks](review/Fit.txt) include 38 sampled extraction positions per tool against the arm, six object gauges, 67 individually sliced STLs and 12 audited DXFs. The three device mounts were checked only at the installed display pose and on removal. The path to that pose with a device attached has not been cleared. Attach after deployment, with independent support.
* [STEP reimport](review/Assemblies.txt), [viewer checks](review/Viewer.txt), [fixture](review/Fixture.txt), [static loads](review/Gravity.txt) and [offline tests](review/Precision.txt) cover separate questions. The 10 lb calculation applies only to the hook at close reach. The proposed spring brakes still lack a proven release, load path and power-loss test. Keep the arm and every device independently restrained.

## File map

Use [print parts](Print/Index.csv) for slicing. [Metal profiles](Metal/Plates.csv) are in millimetres. [Assembled CAD](CAD/Assemblies) is in the robot frame, [tool STEP files](CAD/Tools) show each mounted pose, and [Core](CAD/Core.step) is the bare parked arm. The component meshes in CAD/parts use local coordinates and are for analysis. The [source notes](src/README.md) describe regeneration and external references.

[Installed arm](review/robot.png) · [Gripper close-up](review/hand.png) · [Phone](review/phone.png) · [Camera](review/camera.png) · [Tablet](review/tablet.png) · [Hook](review/hook.png) · [Zero fixture](review/jig.png)
