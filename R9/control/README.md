# R9 control interface

The tool and device selections change the viewer only. They do not change the simulated controller or provide automatic tool recognition. The can hand and iPad profiles are geometry previews only. The laundry controller must never run with either fitted.

The included software is a host-side prototype. It has no device driver and sends no commands to Toto. Run from R9 with Python 3 and NumPy.

```sh
python3 control/test_guard.py
python3 control/test_hatch.py
python3 control/test_controller.py
python3 control/test_telescope.py
python3 control/trace.py
python3 studio/viewer.py
```

## Coordinated motion

`Cycle.tick(feedback, now)` advances a feedback-gated trajectory. Both times use seconds on one monotonic clock. The ten output coordinates, in order, are shoulder pitch, relative elbow pitch, relative wrist pitch, upper travel, middle travel, jaw opening, base yaw, forearm roll, tool roll and load key. Angles are degrees and translation is mm. The key uses a 0–1 command over a 6 mm stroke. The third angle is the local wrist pitch difference applied after forearm roll. The inner stage follows mechanically. Its independent reading is relative to the middle tube. The absolute tip extension equals **middle + inner**. Both linear screws use a provisional 2 mm lead. Their signed turn counts are in the trace.

The driver must establish a referenced, parked mechanism before starting. The two pairs of end switches are upper home, upper extended, middle home and middle extended. A separate permission must confirm an unobstructed opening throughout the cycle. DoorCycle in hatch.py supervises a complete arm cycle and the two door feedback channels. Its opening and closing checks require a parked arm, a clear path and no installed display. The three generated laundry and motion traces assume an open portal. The viewer appends illustrative door movement separately. Simulated grip thresholds are 32 N for the ordinary laundry path and 100 N for its close-lift experiment. Loss thresholds are 24 N and 75 N respectively. None of these are commissioned device settings. Hold requires an explicit low-to-high release command. The example plant emulates that command after a one-second pause in the two pickup cycles. The interactive viewer waits for the Release button.

The default path uses long reach. Pass heavy or art from studio/poses.py to the Cycle constructor for the close lift or the unloaded articulation sweep. The close lift checks the retracted limit and both travel readings before accepting a locked key. A positive key reading is required on draw and curl. Drive overload, temperature and brake readiness are Boolean inputs from a future hardware adapter. Yaw (−36° to +52°), forearm roll and tool roll (each ±125°) stay neutral until the arm is out. The unloaded sweep includes low positions on both sides. Only the simulated traces have sampled interference checks.

A fault latches, requests brake application and returns an empty target tuple. The hardware integration must handle that state with an independent stop, load support, brakes and driver watchdog. Never use a missing target as a command to return to zero. There is no physical homing implementation, brake output, force calibration or trajectory tracking guarantee.

## Telescope position servo

`Telescope.update(sample, target_mm, now)` is a separate low-level motor control prototype. Its absolute target is tip travel from 0 to 104 mm. For a nominal high-level middle target m, the corresponding tip request is 2m. Inputs are referenced output-shaft ticks, independent tip travel, current magnitude, both end switches, permission, stop and sample time. The signed duty request ranges from −0.8 to +0.8. A hardware adapter must implement the zero-duty hold, enforce current limits and own the update deadline. Counts per output revolution and the permissible current are required constructor parameters.

The motor-side simulation uses an idealized encoder, 400 counts per screw turn and a simple velocity plant. The 0.5 A threshold is a test fixture. Do not use it as a motor specification. The full-cycle trace uses ideal position servos with one sample of lag. It does not integrate this separate duty controller or simulate fabric, friction, inertia, brake response or electrical load. Retune and test both layers against measured hardware before coupling them.

## R9 bench supervisors

The shutter uses one roller. Left and right feedback are normalized counts from 0 to 178 over 199.5 mm. Treat any oversized accessory, including the can tool, as a stow inhibit. The lift animation is a position illustration. The fault logic runs separately from the viewer.

Run `python3 control/test_guard.py` from R9. [Guard](guard.py) maps 30 channels and 11 range panels directly from CAD names. [Test log](../Guard/review/control.txt). The thresholds are synthetic fixtures. No device I/O exists.

- On removal call `Service.removed`. A service fixture supplies a known planar target normal to each sensor, nominally at 400 mm. Save 15 valid samples. Reject excess spread or offset. Match the installed serial again on every frame. A missing, stale or replaced panel invalidates the range set. Confirm several real ranges and window crosstalk before hardware use.
- For pressure, tare each fixture with a known unloaded condition. A separate continuity monitor is needed. A contact, loose brace, overload or bad ADC value inhibits the study. Use a rated load cell and an independently limited drive for real force control.
- Supply `Tablet.step` with fresh mechanical feedback and an independent range-clear result. Never treat a valid range packet alone as permission to move. The mock requires support, alignment, brake and lock confirmation. The four saddle and four frame inputs distinguish normal contact from an asymmetric reaction. Faults remain latched. A supported handoff gives no permission to move the base.
- The physical system still needs independent power interruption, guarding, mechanical support on power loss, input diagnostics, motor drivers and a verified stop path. Review [robot safety considerations](https://www.osha.gov/otm/section-4-safety-hazards/chapter-4) before any powered hardware trial.
