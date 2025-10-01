import numpy as np
#number of buses
n=4
# line data
#       F   T    R       X    B/2
lines= [(0, 1, 0.01, 0.04, 0.02),
        (0, 2, 0.05, 0.20, 0.04),
        (1, 2, 0.02, 0.08, 0.025),
        (1, 3, 0.01, 0.04, 0.02),
        (2, 3, 0.03, 0.12, 0.03)]

ybus=np.zeros((n,n), dtype= complex)

for line in lines:
    i, j,r,x,bh= line

    z= complex(r,x)
    y=1/z
    b= complex(0,bh)

    # for non diagonal
    ybus[i,j]-=(y)
    ybus[j,i]-=(y)

    # for diagonal
    ybus[i, i] += y + b
    ybus[j, j] += y + b

print("Ybus matrix:")
print(np.round(ybus, 4))