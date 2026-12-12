# T0-T0 2

A folding robot arm with interchangeable hands, a retractable body mechanism and a set of bench tools. **R11 is the current unpowered fit prototype.** Use the printable motor stand-ins and support the assembly on a bench. The design has no rated payload or physical motion qualification.

![R11 robot assembly](R11/review/robot.png)

## Explore the current build

1. [Download the offline 3D viewer](R11/Toto.html) and open the saved HTML file in a browser. It contains the assembly geometry. GitHub's code preview does not run it.
2. Review the [R11 build guide](R11/README.md), [hardware and cost notes](R11/Metal/README.md), [plate list](R11/Metal/Plates.csv) and [fasteners](R11/Metal/Fasteners.csv). Each tool has a separate screw list in [Metal](R11/Metal/).
3. Start with the [fit checks and print order](R11/Print/README.md). All 67 entries in the [print index](R11/Print/Index.csv) are included. Their quantities total 81 pieces across the available configurations. Choose the tool you are building before buying hardware or printing.
4. Open the [STEP assemblies](R11/CAD/Assemblies/), [component geometry](R11/CAD/parts/), [fabrication drawings](R11/Metal/) and [calibration targets](R11/control/).

## Software

The [R11 control library](R11/control/README.md) contains the joint readback, compensation, jaw geometry and calibration calculations. Its synthetic test can run on a computer with Python and NumPy.

```sh
python3 R11/control/test_precision.py
```

The test passed on the published source, including 303 jaw openings and the tool-center checks. No physical actuator was exercised.

The [generator sources](R11/src/README.md) use CadQuery, NumPy, trimesh, manifold3d and ezdxf. Use a disposable build directory because the generators replace outputs. R9 body references and the [earlier control prototype](R9/control/README.md) are included for context. R9 and R11 parts are revision-specific. The supplied R11 viewer is ready to open. Regenerating its motor visualization from scratch also needs vendor reference meshes for RS04, RS06 and RS00 under `R10/work/`. Vendor downloads, slicer profiles and scratch workspaces are excluded.
