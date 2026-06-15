print("1")
import sympy as sp
cena_1_za_gram = sp.Rational(150, 650)
cena_2_za_gram = sp.Rational(120, 500)
if cena_1_za_gram < cena_2_za_gram:
    cena_levnejsi = cena_1_za_gram
    cena_drazsi = cena_2_za_gram
else:
    cena_levnejsi = cena_2_za_gram
    cena_drazsi = cena_1_za_gram
utrata = 600
hmotnost_boruvek = utrata / cena_levnejsi
cena_u_drazsiho = hmotnost_boruvek * cena_drazsi
print(f"Hmotnost koupených borůvek: {hmotnost_boruvek} g")
print(f"Cena u dražšího prodejce: {cena_u_drazsiho} Kč")

print("2")
T, l, g = sp.symbols('T l g', positive=True)
rovnice = sp.Eq(T, 2 * sp.pi * sp.sqrt(l / g))
vyjadrena_delka = sp.solve(rovnice, l)[0]
print("l = ", vyjadrena_delka)

print("6")
d, x = sp.symbols('d x', positive=True)
cena_bezi = (sp.Rational(65, 10) / 100) * d * sp.Rational(348, 10)
cena_power = (sp.Rational(58, 10) / 100) * d * (sp.Rational(348, 10) + x)
rovnice = sp.Eq(cena_bezi, cena_power)
reseni_x = sp.solve(rovnice, x)[0]
print(f"Litr power paliva byl dražší o: {float(reseni_x)} Kč")

# print("9")
# s tímhle si nevím rady

print("11")
x, y, c = sp.symbols('x y c')
rovnice_pro_c = sp.Eq(1*1 + 2*0 + c, 0)
c_vysledek = sp.solve(rovnice_pro_c, c)[0]
print(f"11.1 Obecná rovnice přímky q: x + 2y + ({c_vysledek}) = 0")
A, B = 1, 2
C1 = 4
C2 = c_vysledek
vzdalenost = sp.Abs(C1 - C2) / sp.sqrt(A**2 + B**2)
print(f"11.2 Vzdálenost přímek p a q: {vzdalenost} (přibližně {float(vzdalenost):.2f})")

print("15")
kostka_6 = list(range(1, 7))  # [1, 2, 3, 4, 5, 6]
kostka_8 = list(range(1, 9))  # [1, 2, 3, 4, 5, 6, 7, 8]
celkem_moznosti = len(kostka_6) * len(kostka_8)  # 6 * 8 = 48
priznive_X = 0
priznive_Y = 0
priznive_Z = 0
for k1 in kostka_6:
    for k2 in kostka_8:
        if k1 % 2 != 0 and k2 % 2 != 0:
            priznive_X += 1
        if (k1 + k2) % 2 != 0:
            priznive_Y += 1
        if (k1 + k2) % 2 == 0:
            priznive_Z += 1
P_X = sp.Rational(priznive_X, celkem_moznosti)
P_Y = sp.Rational(priznive_Y, celkem_moznosti)
P_Z = sp.Rational(priznive_Z, celkem_moznosti)
print(f"P(X) = {P_X} (= {float(P_X)})")
print(f"P(Y) = {P_Y} (= {float(P_Y)})")
print(f"P(Z) = {P_Z} (= {float(P_Z)})")

# print("13")
# s tímhle si taky nevím rady
