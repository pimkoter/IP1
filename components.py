import math

COMPONENTS: list[list[float]] = [
    [  # Caps (nF)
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
    [
        # Inductors (mH)
        0.15,
        0.22,
        0.33,
        0.47,
        0.68,
        1,
        1.5,
        2.2,
        3.3,
        4.7,
        6.8,
    ],
    [
        # Resistors (Ohm)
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
    ],
]


# ==
# Attenuation calculation
# ==
def calcAtten(r1: float, r2: float) -> float:
    load: float = 4.0
    return (load * r2) / (load * r1 + r1 * r2 + load * r2)


def attenuations(Components: list[list[float]]) -> list[float]:
    Resistors: list[float] = Components[2]

    i: int = 0
    j: int = 0
    list: list[list[float]] = []

    for i in Resistors:
        for j in Resistors:
            list.append([calcAtten(i, j), i, j])

    return sorted(list)


# ==
# Crossover frequency calculation
# ==


def calcCross(l: float, c: float) -> float:
    return 1 / (2 * math.pi * math.sqrt((c * 1e-9) * (l * 1e-3)))


def calcQ(r: float, l: float, c: float) -> float:
    return r * math.sqrt((c * 1e-9) / (l * 1e-3))


def crossOverFreq(Components: list[list[float]]) -> list[float]:
    Capacitors: list[float] = Components[0]
    Inductors: list[float] = Components[1]

    list: list[list[float]] = []

    for c in Capacitors:
        for l in Inductors:
            list.append([calcCross(l=l, c=c), calcQ(r=4, c=c, l=l), c, l])

    return sorted(list)


# attenuation: list[list[float]] = attenuations(COMPONENTS)
frequencies: list[list[float]] = crossOverFreq(COMPONENTS)

for i in frequencies:
    print(i)
