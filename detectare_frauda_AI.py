import numpy as np

# 1. Matricea tranzactiilor normale ale clientului: [Suma (RON), Ora (0-24), Distanta (km)]
A = np.array([
    [50,  14, 2],
    [80,  18, 5],
    [45,  12, 1],
    [120, 19, 8],
    [65,  15, 3]
], dtype=float)

# 2. Calcularea profilului obisnuit (vectorul mediu / centroidul)
profil_normal = np.mean(A, axis=0)
print("Profilul normal al clientului (Suma, Ora, Distanta):", np.round(profil_normal, 2))

# 3. Functie pentru distanta euclidiana (norma L2)
def distanta_euclidiana(v1, v2):
    return np.linalg.norm(v1 - v2)

# 4. Functie pentru similaritatea cosinus
def similaritate_cosinus(v1, v2):
    produs_scalar = np.dot(v1, v2)
    norme = np.linalg.norm(v1) * np.linalg.norm(v2)
    if norme == 0:
        return 0
    return produs_scalar / norme

# 5. Stabilirea pragului de alerta pe baza istoricului
distante_istoric = [distanta_euclidiana(rand, profil_normal) for rand in A]
prag_alerta = np.mean(distante_istoric) * 3
print(f"Prag de alerta (distanta maxima normala): {prag_alerta:.2f}\n")

# 6. Testarea a doua tranzactii noi
tranzactii_noi = {
    "Tranzactie Normala (Supermarket)": np.array([90, 16, 4], dtype=float),
    "Tranzactie Suspecta (Online noaptea)": np.array([2500, 3, 450], dtype=float)
}

for nume, tranzactie in tranzactii_noi.items():
    dist = distanta_euclidiana(tranzactie, profil_normal)
    sim = similaritate_cosinus(tranzactie, profil_normal)
    
    print(f"--- {nume} ---")
    print(f"Date tranzactie: {tranzactie}")
    print(f"Distanta fata de profil: {dist:.2f}")
    print(f"Similaritate cosinus: {sim:.4f}")
    
    if dist > prag_alerta:
        print("STATUS: [ALERTA FRAUDA] - Tranzactie blocata pentru verificare!\n")
    else:
        print("STATUS: [APROBATA] - Comportament normal.\n")