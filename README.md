# T0-T0 2 • Folding arm and interchangeable tools

R11 folds a three-joint arm into the robot's chest. One palm accepts three sizes of parallel jaws. The same wrist can carry a phone, camera, tablet mast or hook prototype.

[![CAD rendering of T0-T0 2 with the chest open and large jaws deployed](R11/review/robot.png)](previews/T0-T0-2.stl)

**[Rotate the full robot](previews/T0-T0-2.stl) · [Build guide](BUILD.md) · [Parts list](BOM.csv) · [Download the interactive viewer](https://raw.githubusercontent.com/dekayrekords-oss/T0-T0-2/main/R11/Toto.html)**

| [Deployed arm in 3D](previews/Arm.stl) | [Folded in the chest in 3D](previews/Folded.stl) |
| :---: | :---: |
| [![Arm with large parallel jaws](R11/review/arm.png)](previews/Arm.stl) | [![Large hand folded against the arm](R11/review/fold.png)](previews/Folded.stl) |

Click a picture to rotate a reduced assembly on GitHub. For the moving model, save the viewer as an HTML file and open it locally. Use the tool selector and drag the slider to inspect a position. All pictures are CAD renders.

## Build one configuration

Start with the [supported dry fit](BUILD.md). One large-hand bench set uses **31 distinct files and 41 printed pieces** before gauges and chest parts. Select just one jaw size and check the mating parts before ordering hardware.

[![Three matched pairs of jaws for the common palm](R11/review/line.png)](R11/Print/04_palm/)

| Task | Files |
| --- | --- |
| Prepare prints | [Selection totals](PRINT_GROUPS.csv) · [Print index](R11/Print/Index.csv) · [Assembly steps](R11/Print/README.md) |
| Fit the donor | [264 body references](BODY_INDEX.csv) · [Seven R11 replacements](R11/Print/03_chest/) · [Clearance study](R11/review/Clearance.txt) |
| Inspect dimensions | [STEP assemblies](R11/CAD/Assemblies/) · [Metal profiles](R11/Metal/Plates.csv) · [Fasteners](R11/Metal/Fasteners.csv) · [Hardware details](R11/Metal/README.md) |
| Compare tools | [Hand](R11/review/hand.png) · [Phone](R11/review/phone.png) · [Camera](R11/review/camera.png) · [Tablet](R11/review/tablet.png) · [Hook](R11/review/hook.png) |

**Unpowered fit prototype.** Use the individual print files for fabrication. The arm locks, electrical system and load capacity still need engineering and physical verification. See the [R11 design notes](R11/README.md) for the scope of the available evidence.

## Software

The [R11 control library](R11/control/README.md) contains the joint readback, compensation, jaw geometry and calibration calculations. Its synthetic test can run on a computer with Python and NumPy.

```sh
python3 R11/control/test_precision.py
```

The test passed on the published source, including 303 jaw openings and the tool-center checks. No physical actuator was exercised.

The [generator sources](R11/src/README.md) use CadQuery, NumPy, trimesh, manifold3d and ezdxf. Use a disposable build directory because the generators replace outputs. R9 body references and the [earlier control prototype](R9/control/README.md) are included for context. R9 and R11 parts are revision-specific. The supplied R11 viewer is ready to open. Regenerating its motor visualization from scratch also needs vendor reference meshes for RS04, RS06 and RS00 under `R10/work/`. Vendor downloads, slicer profiles and scratch workspaces are excluded.
