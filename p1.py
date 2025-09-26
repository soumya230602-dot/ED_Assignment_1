from numpy import *
from matplotlib.pylab import *

c=1
v = linspace(0.01, 0.9999, 500)


y = 5*v


plot(v, y)
xlabel('v/c')
ylabel('Difference')
title('Difference between galilean and lorentz transformation vs velocity')

grid()
show()
