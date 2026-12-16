import numpy as np
import modulis3 as md

skaits = 1000

izmeri = np.array([10,50,70,100,150,200])
print(str(izmeri))
varbutibas = np.linspace(0,1,201,endpoint=True)
caursites_skaits = np.zeros((izmeri.shape[0], varbutibas.shape[0]))
rng = np.random.default_rng()
for k, o in np.ndenumerate(izmeri):
    izmers = int(o)
    for i, varbutiba in np.ndenumerate(varbutibas):
        print(izmers,varbutiba)
        M = rng.random((skaits,izmers,izmers))
        M = np.where(M <=varbutiba, 1,0)
        vadoso_skaits = 0 
        for j in M:
            j = md.matrix_update(j)
            a = j[izmers-1,:]
            vadoss = np.any(a==2)
            if vadoss:
                vadoso_skaits += 1
        caursites_skaits[k,i] = vadoso_skaits
caursites_varbutibas = caursites_skaits.T/skaits    # pagriež vertikāli, lai csv var ielasīt
virsraksti = []
for i in izmeri:
    virsraksti.append(str(i))
headeris = ",".join(virsraksti)
np.savetxt("rezultati_scipy.csv",caursites_varbutibas,delimiter=",",header=headeris,fmt="%.3f")
