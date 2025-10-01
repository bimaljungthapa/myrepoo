import numpy as np 
import matplotlib.pyplot as plt

x=np.array([1,2,3,4])
y=np.array([2,3,1,4])
n= len(x)
def lag(X,x,y,n):
 
    result=0
    for i in range(n):
         neu=1
         den=1
         for j in range(n):
            if i !=j:
                neu*=(X-x[j])
                den*=(x[i]-x[j])

         term=(neu/den)*y[i]
         result+=term
    return result
print(lag(2,x,y,n))


                
    