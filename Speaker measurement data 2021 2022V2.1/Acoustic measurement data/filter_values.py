import math

COMPONENTS: list[list[float]] = [
    [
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
    ],
    [0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5, 2.2, 3.3, 4.7, 6.8],
    [1, 1.5, 1.8, 2.2, 2.7, 3.3, 4.7, 5.6, 6.8, 8.2, 10, 12, 15, 18, 22],
]


def cutoff(cap_list, ind_list) -> list[(float,float,float,float)]:
    cof: list[(float,float,float,float)] = []
    for c in cap_list:
        for l in ind_list:
            f: float = 1 / (2 * math.pi * math.sqrt((c * 1e-9) * (l * 1e-3)))
            q: float = 4 * math.sqrt((c * 1e-9)/(l * 1e-3))
            cof.append((round(f, 2), round(q, 2), c, l))

    return sorted(cof)

cof = cutoff(COMPONENTS[0], COMPONENTS[1])
for c in cof:
    print("f=",c[0],"Hz, q=",c[1],", c=",c[2],"uF, l=",c[3],"mH",sep="")