# Forule voor rechter grens
def leftb(L, R, C):
    R2L = R / (2 * L * 10**-3)
    return -R2L + (R2L**2 + 1 / ((L * 10**-3) * (C * 10**-9))) ** 0.5


# Formule voor linker grens
def rightb(L, R, C):
    R2L = R / (2 * L * 10**-3)
    return R2L + (R2L**2 + 1 / ((L * 10**-3) * (C * 10**-9))) ** 0.5


# Mogelijke capacitors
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

# Mogelijke inductors
induc = [0.15, 0.22, 0.33, 0.47, 0.68, 1, 1.5, 2.2, 3.3, 4.7, 6.8]

# Mogelijke resitances
res = [1, 1.5, 1.8, 2.2, 2.7, 3.3, 4.7, 5.6, 6.8, 8.2, 10, 12, 15, 18, 22]
left = []
right = []

for c in caps:
    for r in res:
        for l in induc:
            left.append(leftb(l, r, c))
            right.append(rightb(l, r, c))

result = []
for i in range(len(left)):
    result.append((left[i], right[i]))

# Sorteer van klein naar groot
result.sort()

for i in result:
    print(i)
