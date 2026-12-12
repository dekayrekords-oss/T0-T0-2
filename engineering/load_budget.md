# Sizing a future power drive

The manual bench model has no payload rating. These estimates size a possible drive and identify the tests needed before loading the arm. Run `python3 engineering/load_budget.py` from the project root to reproduce them. Change the provisional values in the Arm class when measurements are available.

## Horizontal reach

The representative contact is 136 + 118 + 104 + 65 = 423 mm forward of the shoulder. The end of the hooked jaw lies another 7 mm out. The 1 kg dry denim assumption contributes 4.15 N·m at the shoulder and 2.81 N·m at the elbow. Weigh the actual garment, especially if damp.

The example adds 0.40 kg for the upper assembly, 0.40 kg for the barrel, 0.25 kg for the extension and 0.15 kg for the wrist. These are allowances, not measured masses. The shoulder carries every distal mass through the extra 136 mm, plus the upper link's own moment.

| Quantity | Shoulder | Elbow |
|---|---:|---:|
| Static gravity moment including provisional hardware | 6.50 N·m | 3.84 N·m |
| Joint output with a provisional 2× motion allowance | 13.00 N·m | 7.67 N·m |
| Equivalent input at 1:1 and 70% efficiency | 18.58 N·m | 10.96 N·m |

For an actual gearbox, divide the last row by the speed reduction ratio and recompute using the measured efficiency. Verify continuous torque at operating speed, holding current and thermal limits. A stall rating alone cannot establish sustained lift. The calculation is planar. It omits impact, torsion from the side offset, backlash, braking and fatigue.

At the straight bench pose, a single shoulder index pin 10 mm from the axis could see about 650 N tangential force from the static moment alone. The 8 mm radius elbow index could see about 480 N. These numbers identify concentrated bearing loads. Check local bearing, tear-out and bending at the bores before any loaded use. A printed fit sample cannot qualify this joint.

## Holding fabric

With two friction surfaces, assumed friction coefficient 0.40 and grip margin 2.5, the target normal force per jaw is 1 × 9.80665 × 2.5 / (2 × 0.40) = 30.6 N. The small screw acts only 5.5 mm from the hinge. With a contact 36 mm from the hinge, ideal screw tension would be about 200 N before losses. Measure slip and inspect for marking on a spare seam. Engage the curled tip behind a waistband when possible. The model does not demonstrate picking a flat garment off the floor.

## Stability

Measure the horizontal distance from the combined robot centre of gravity to the forward ground contact line with the arm out. Compare robot mass times this restoring distance with payload mass times its distance beyond the same line. The wheel support polygon, drive braking and floor slope matter. No tip margin has been established. Keep the robot out of the initial bench tests.
