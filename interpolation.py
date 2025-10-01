import numpy as np
def forward_inter(x,y):
    n=len(x)
    diff_table=np.zeros(n,n)
    diff_table[:,0]=y.copy()

    #getting the difference table
    for  i in range(1,n):
        for j in range(n-i):
            diff_table[j][i]=diff_table[ ]