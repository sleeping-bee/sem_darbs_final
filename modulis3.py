import numpy as np

def hor_segments(A):
    Q = np.copy(A)
    modulis = A.shape[1]
    for i, rinda in enumerate(Q):
        b = np.where(rinda==0,1,0)
        rinda[:] = np.cumsum(b) + modulis*i #
    return Q # atgriež A formas matricu, Q_i,j = piederība rindas grupai
def ver_segments(A):
    Q = np.copy(A.T)
    modulis = A.shape[0]
    for i,rinda in enumerate(Q):
        b = np.where(rinda==0,1,0)
        rinda[:] = np.cumsum(b) + modulis*i
    return Q.T #tas pats kas hor_segments, tikai kolonnām

def axis_update(rindas,p): # dabū updeitojamās rindas un rindu grupas
    aktivas_grupas = p[rindas==2]
    p = np.where(np.isin(p,aktivas_grupas),p,-1)
    rindas = np.where((rindas!=0)&(p>=0),2,rindas)
    return rindas

def ver_update(kolonnas,q): # 
    aktivas_grupas = q[kolonnas==2]
    q = np.where(np.isin(q,aktivas_grupas),q,-1)
    kolonnas = np.where((kolonnas!=0)&(q>=0),2,kolonnas)
    return kolonnas
def matrix_update(A):
    P = hor_segments(A)
    Q = ver_segments(A) # grpuējumi
    sum_1 = np.sum(A)
    A[0,:] = 2*A[0,:] # 
    sum_2 = np.sum(A)
    while sum_2 != sum_1:
        sum_1 = sum_2
        rindas = np.any(A==2,axis=1)
        A[rindas] = axis_update(A[rindas],P[rindas])
        kolonnas = np.any(A==2,axis=0)
        A[:,kolonnas] = axis_update(A[:,kolonnas],Q[:,kolonnas])
        sum_2 = np.sum(A)
    return A # N!B! šie palagi ir ekvivalenti sp.ndimage.label


        
        
