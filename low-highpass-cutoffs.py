# Mogelijke capacitances
caps = [
    100,
    220,
    330,
    470,
    680,
    1000,
    1500,
    2200,
    2700,
    3300,
    3900,
    4700,
    5600,
    6800,
    8200,
    15000,
    22000,
    33000,
    47000,
    100000,
    150000,
    220000,
    330000,
]
# Mogelijke resistances
res = [
    1,
    1.5,
    1.8,
    2.2,
    2.7,
    3.3,
    4.7,
    5.6,
    6.8,
    8.2,
    10,
    12,
    15,
    18,
    22,
]
cutoff = []

for c in caps:
    for r in res:
        cutoff.append(
            # Formule voor cutoff frequentie (-3dB verschil)
            1
            / (c * r * 10**-9)
        )
# Sorteer van klein naar groot
cutoff.sort()

for n in cutoff:
    print(n)
