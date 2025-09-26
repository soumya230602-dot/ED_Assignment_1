from numpy import *
from matplotlib.pyplot import *


beta = 0.5
#c=1
phi = arctanh(beta)

R =array([[cos(phi), -sin(phi)],
              [sin(phi), cos(phi)]])


ex  = array([1, 0])
ect = array([0, 1])

ex_p  = R @ ex
ect_p = R @ ect

fig, ax = subplots()

ax.axhline(0, color='k')
ax.axvline(0, color='k')


ax.plot([0, ex_p[0]], [0, ex_p[1]], 'b--', label="x'")
ax.plot([0, ect_p[0]], [0, ect_p[1]], 'g--', label="ct'")

ax.set_title(f"Lorentz boost: β={beta}")
ax.set_xlabel("x")
ax.set_ylabel("ct")
ax.set_aspect('equal')
ax.legend()
ax.grid(True, ls=':')

show()
