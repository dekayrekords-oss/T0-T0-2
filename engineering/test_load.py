from load_budget import Arm,G
from math import isclose
a=Arm()
assert isclose(a.contact_radius,.423)
e,s=a.moments()
assert isclose(s-e,G*.136*(.4/2+.4+.25+.15+1))
a.upper_mass=a.forearm_mass=a.extension_mass=a.wrist_mass=0
e,s=a.moments()
assert isclose(e,.287*G) and isclose(s,.423*G)
assert isclose(a.grip_force(),G*2.5/.8)
a.payload=0
assert a.moments()==(0,0) and a.grip_force()==0
print('PASS. Reach, mass transfer across elbow, payload-only, opposing pads and unloaded limits.')
