# Rekurzív megoldás a CSES "Számjegy lekérdezések" feladathoz
# A feladat: adott pozíció k az "123456789101112..." sorozatban -> melyik számjegy van ott?

def lekerdezes(k, hossz=1, kiindulo_pozicio=1):
    """
    Meghatározza a k. pozícióban lévő számjegyet a végtelen sorozatban.
    Paraméterek:
        k (int): pozíció (1-indexelt)
        length (int): aktuális blokk számjegyhossza
        start (int): aktuális blokk kezdőszáma
    Visszatér:
        str: a keresett számjegy
    """
    # Aktuális blokk mérete (hány számjegy van ebben a blokkban)
    blokk_meret = (9 * kiindulo_pozicio * hossz)
    if k <= blokk_meret:
        # Megtaláltuk a blokkot
        szam_pozicio = (k - 1) // hossz
        szamjegy_helye = (k - 1) % hossz
        szam = kiindulo_pozicio + szam_pozicio
        return str(szam)[szamjegy_helye]
    else:
        # Lépjünk a következő blokkra rekurzívan
        return lekerdezes(k - blokk_meret, hossz + 1, kiindulo_pozicio * 10)

# Bemenet beolvasása
lekerdezesek_szama = int(input().strip())  # lekérdezések száma
for _ in range(lekerdezesek_szama):
    k = int(input().strip())
    print(lekerdezes(k))