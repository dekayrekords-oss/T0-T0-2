#!/usr/bin/env python3
"""Transparent first-pass static load budget for Toto's clothes-lifting arm.

All lengths are metres and masses kilograms. Defaults are planning assumptions,
not measured properties. Replace them with measured values before selecting
servos or attempting a lift.
"""
from dataclasses import dataclass
import argparse

G = 9.80665

@dataclass
class Arm:
    shoulder_to_elbow: float = 0.136
    elbow_to_housing_end: float = 0.118
    extension: float = 0.104
    wrist_to_contact: float = 0.065
    payload: float = 1.0
    upper_mass: float = 0.40
    forearm_mass: float = 0.40
    extension_mass: float = 0.25
    wrist_mass: float = 0.15
    dynamic_factor: float = 2.0
    transmission_efficiency: float = 0.70
    grip_friction: float = 0.40
    grip_safety: float = 2.5

    @property
    def contact_radius(self):
        return self.shoulder_to_elbow + self.elbow_to_housing_end + self.extension + self.wrist_to_contact

    def moments(self):
        """Return gravity moments at elbow and shoulder before safety factor."""
        distal = self.forearm_mass + self.extension_mass + self.wrist_mass + self.payload
        distal_radius = (self.elbow_to_housing_end + self.extension + self.wrist_to_contact)
        elbow = G * (self.forearm_mass * self.elbow_to_housing_end / 2
                     + self.extension_mass * (self.elbow_to_housing_end + self.extension / 2)
                     + self.wrist_mass * (self.elbow_to_housing_end + self.extension + self.wrist_to_contact / 2)
                     + self.payload * distal_radius)
        shoulder = G * (self.upper_mass * self.shoulder_to_elbow / 2
                        + elbow / G
                        + distal * self.shoulder_to_elbow)
        return elbow, shoulder

    def input_equivalent_torque(self):
        elbow, shoulder = self.moments()
        return elbow * self.dynamic_factor / self.transmission_efficiency, shoulder * self.dynamic_factor / self.transmission_efficiency

    def grip_force(self):
        # Two opposing jaws: 2*mu*N must exceed payload weight with margin.
        return self.payload * G * self.grip_safety / (2 * self.grip_friction)

def report(a: Arm) -> str:
    e, s = a.moments()
    et, st = a.input_equivalent_torque()
    return (f"contact radius: {a.contact_radius*1000:.0f} mm\n"
            f"gravity moment: elbow {e:.2f} N·m, shoulder {s:.2f} N·m\n"
            f"torque before losses at 1 to 1 ratio (factor {a.dynamic_factor:g}, efficiency {a.transmission_efficiency:.2f}): "
            f"elbow {et:.2f} N·m, shoulder {st:.2f} N·m\n"
            f"minimum opposing-jaw normal force (safety {a.grip_safety:g}, μ {a.grip_friction:.2f}): {a.grip_force():.1f} N")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--payload", type=float, default=1.0, help="payload mass in kg")
    p.add_argument("--dynamic-factor", type=float, default=2.0)
    p.add_argument("--efficiency", type=float, default=.70)
    ns = p.parse_args()
    a = Arm(payload=ns.payload, dynamic_factor=ns.dynamic_factor, transmission_efficiency=ns.efficiency)
    print(report(a))
