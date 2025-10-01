import matplotlib.pyplot as plt
import numpy as np
x=[1,2,3,4,5,6]
y=[1,2,3,4,5,6]
yp=np.linspace(1,10,100)
#plt.plot(x,y,label="learning")
plt.xlabel("x")
plt.ylabel('y')
plt.legend()
plt.grid(True)

print(y)
#marker="o" # anything can be written as marker
#marker|line|color
#:r this means point will be a circle : it is a dotted line and r is the color  
# linestyle="dotted" , dashed etc
# subplot it plots more than two graphs if you need
#
#plt.subplot(2,1,1)
#plt.subplot(1,2,2)

plt.scatter(x,y,marker='o',s=50) #gives all the points instead of the curve 
plt.colorbar()
plt.show()