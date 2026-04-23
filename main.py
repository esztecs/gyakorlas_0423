# elso feladat
def generator():
    for i in range(1, 6):
        yield i

for szam in generator():
    print(szam)

print("--------------")

# masodik feladat
def generator():
    for i in range(10):
        if i % 2 == 0:
            yield i
for szam in generator():
    print(szam)

print("--------------")

# harmadik feladat
negyzetszam = lambda x: x * x
print(negyzetszam(5))

print("--------------")

# negyedik feladat
lista = [x * 3 for x in range(1, 11) if x % 2 == 1]
print(lista)

print("--------------")

# otodik feladat
szamok = [10, 15, 20, 25]
eredmeny_map = list(map(lambda x: x * 3, szamok))

print(eredmeny_map)

print("--------------")

# hatodik feladat





