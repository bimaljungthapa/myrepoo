import numpy as np
import matplotlib.pyplot as plt

a=np.array([[5,5,10,4,150],
            [3,2,3,9,96],
            [3,10,7,5,132],
            [5,4,8,2,121]],dtype=float)  

def jordan(a):
    n=len(a)

    for i in range(n):
        a[i]=a[i]/a[i,i]  # the whole row should be operated 
        for j in range(n):
            if i!=j :
                factor= a[j,i]
                a[j]=a[j]-factor*a[i]
    return a[:,-1]

A=jordan(a)
print(A)
