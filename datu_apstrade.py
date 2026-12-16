import numpy as np
import matplotlib.pyplot as plt
import modulis3 as md

def matrix_gen(size,p,rng):
    M = rng.random((size,size))
    M = np.where(M<=p,1,0)
    M = md.matrix_update(M)
    return M

data_input = np.loadtxt("rezultati_final.csv",delimiter=",", skiprows=1)
with open("rezultati_final.csv") as f:
    headeris = f.readline().lstrip("# ").rstrip("\n").split(",")

data = np.copy(data_input.T)
varbutibas = np.linspace(0,1,data.shape[1],endpoint=True)
datu_deltas = np.diff(data, axis=0) # pirmais id
delta = varbutibas[1]-varbutibas[0]
atvasinajumi = np.empty((data.shape[0],data.shape[1]-1))
pirmas_vertibas = np.empty(data.shape[0])
pirmas_vertibas = np.empty(data.shape[0])
pedejas_vertibas = np.empty(data.shape[0])
apgriezts = np.fliplr(np.copy(data))

for i in range(data.shape[0]):
    pirmas_vertibas[i] = np.argmax(data!=0,axis=1)[i]
    pedejas_vertibas[i] = data.shape[1] -np.argmax((apgriezts-1) != 0,axis=1)[i]

for i in range(data.shape[1]-1):
    atvasinajumi[:,i] = (data[:,i+1]-data[:,i])/delta

atvasinajumu_piki = np.argmax(atvasinajumi,axis=1)
piku_novirzes = atvasinajumu_piki-pirmas_vertibas
videja = np.average(atvasinajumu_piki)
plt.rcParams.update({"text.usetex":True, "font.family":"serif"})

fig, ax = plt.subplots(figsize=(5,5))
for i in range(data.shape[0]):
    ax.plot(varbutibas,data[i],label=fr"$n={headeris[i]}$")
ax.set_xlabel(r"$p$")
ax.set_ylabel(r"$P_{con}$")
ax.legend()
plt.savefig("datu_grafiki/varbutibas.pdf",format="pdf",dpi=80)
plt.close(fig)


fig,ax = plt.subplots()
for i in range(atvasinajumi.shape[0]):
    ax.plot(varbutibas[:-1],atvasinajumi[i],label=fr"$n={headeris[i]}$")
ax.set_xlabel(r"$p$")
ax.set_ylabel(r"$P_{conv}'$")
ax.legend()
plt.savefig("datu_grafiki/atvasinajumi.pdf",format="pdf",dpi=80)
plt.close(fig)

header_nums= []
for j in range(len(headeris)):
    header_nums.append(int(headeris[j]))
fig,ax = plt.subplots()
ax.errorbar(header_nums,atvasinajumu_piki/100,piku_novirzes/100,fmt='o',capsize=6,label="kritiskās varbūtības")
ax.axhline(videja/100,linestyle="--")
ax.set_ylabel(r"$p$")
ax.set_xlabel(r"$n$")
ax.set_xscale("log")
ax.grid(visible=True)
plt.savefig("datu_grafiki/kritiskas_varbutibas.pdf",format="pdf",dpi=80)
plt.close(fig)

rng = np.random.default_rng()
zimejamas_varbutibas = np.array([pirmas_vertibas[:],
                                 atvasinajumu_piki[:],
                                 pedejas_vertibas[:]])

for i in range(zimejamas_varbutibas.shape[1]):
    for k in range(zimejamas_varbutibas.shape[0]):
        n = header_nums[i]
        p = varbutibas[int(zimejamas_varbutibas[k,i])]
        fig,ax = plt.subplots()
        ax.matshow(matrix_gen(n,p,rng))
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(rf"$n={n},\ p={p:.2f}$")
        plt.savefig(f"grafiki/izmers{n}_p{p:.2f}.pdf",format="pdf",dpi=300)
        plt.close(fig)
        

    


