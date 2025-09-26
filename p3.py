from matplotlib.pylab import *



x=[0.01,0.5,0.9999]
y=[1.0005,1.155,70.71]
plot(x,y)
scatter(x,y)
xlabel("v/c")
ylabel("Lifetime (in unit of $\\tau$)")
title("Velocity vs lifetime")
show()
