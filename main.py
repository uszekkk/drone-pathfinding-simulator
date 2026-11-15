# ==========================================
# DRON - ETAP 1: jedna kompletna misja
# ==========================================
# Co jest gotowe: mapa i latanie (funkcja lec_do).
# Co robisz TY: funkcje odbierz_paczki() i rozladuj()
#               oraz kolejnosc misji na samym dole.


# ---------- MAPA ----------

BAZA = (0, 0)                 # stad dron startuje i tu oddaje paczki
PRZESZKODY = [(2, 2)]         # pola, przez ktore NIE wolno leciec
PACZKI = {(4, 2): 3}          # w polu (4, 2) czekaja 3 paczki
LIMIT = 3                   # dron uniesie najwyzej 5 paczek naraz
ROZMIAR = 7



# ---------- LATANIE (gotowe, nie musisz zmieniac) ----------

def policz_trase(start_x, start_y, cel_x, cel_y, najpierw_poziomo):
    """Zwraca liste pol, przez ktore przeleci dron.
    Np. z (0,0) do (2,1) najpierw poziomo: [(1,0), (2,0), (2,1)]"""
    pola = []
    x = start_x
    y = start_y

    if najpierw_poziomo:
        # najpierw w prawo/lewo...
        while x < cel_x:
            x = x + 1
            pola.append((x, y))
        while x > cel_x:
            x = x - 1
            pola.append((x, y))
        # ...potem w gore/dol
        while y < cel_y:
            y = y + 1
            pola.append((x, y))
        while y > cel_y:
            y = y - 1
            pola.append((x, y))
    else:
        # najpierw w gore/dol...
        while y < cel_y:
            y = y + 1
            pola.append((x, y))
        while y > cel_y:
            y = y - 1
            pola.append((x, y))
        # ...potem w prawo/lewo
        while x < cel_x:
            x = x + 1
            pola.append((x, y))
        while x > cel_x:
            x = x - 1
            pola.append((x, y))

    return pola


def czy_trasa_wolna(pola):
    for pole in pola:
        if pole in PRZESZKODY:
            return False
    return True


def lec_do(dron, cel_x, cel_y):

    # wariant 1: najpierw poziomo
    # trasa = policz_trase(dron["x"], dron["y"], cel_x, cel_y, True)

    # # jak wariant 1 jest zablokowany, probujemy wariant 2: najpierw pionowo
    # if not czy_trasa_wolna(trasa):
    #     trasa = policz_trase(dron["x"], dron["y"], cel_x, cel_y, False)

    # # jak oba sa zablokowane - nie lecimy
    # if not czy_trasa_wolna(trasa):
    #     print("Nie da sie doleciec, przeszkoda!")
    #     return False
    
    x = dron['x']
    y = dron['y']
    if (x, y) == (cel_x, cel_y):
        print("Jestesmy juz na starcie")
        return True
    rodzic = bfs(x, y)
    traska = trasa(rodzic, (x, y), (cel_x, cel_y))


    if traska == []:
        print("Brak dostępnej trasy")
        return False

    # kazde pole kosztuje 1 baterii
    traska.pop(0)
    koszt = len(traska) 
    if koszt > dron["bateria"]:
        print("Za malo baterii!")
        return False

    # wszystko ok - lecimy
    dron["x"] = cel_x
    dron["y"] = cel_y
    dron["bateria"] = dron["bateria"] - koszt
    for pole in traska:
        dron["historia"].append(pole)
    return True


# ---------- TWOJE FUNKCJE ----------

def rozladuj(dron):
    x = dron['x']  
    y = dron['y']
    if (x,y) == (0, 0):
        paczki = dron['paczki']
        dron['dostarczone'] += paczki
        dron['paczki'] = 0
    else: 
        return 0
    return paczki  


def odbierz_paczki(dron, miejsce):
    x = dron['x']  
    y = dron['y']
    odebrane = 0
    wspolrzedne = (x, y)
    if (x,y) == miejsce:
        if (x,y) not in dron['odebrane_miejsca']:
            if dron['paczki'] + PACZKI[miejsce] > LIMIT:
                return 0
            odebrane += PACZKI[miejsce]
            dron['odebrane_miejsca'].append(wspolrzedne)

    return odebrane

def nowy_dron():
    dron = {
    "x": 0,
    "y": 0,
    "bateria": 100,
    "paczki": 0,              # ile paczek niesie TERAZ
    "dostarczone": 0,         # ile paczek oddal w bazie LACZNIE
    "historia": [(0, 0)], 
    "odebrane_miejsca": []      # wszystkie pola, przez ktore przelecial
    }
    
    return dron
def sasiedzi(dron):
    kandydaci = {}
    x = dron['x']
    y = dron['y']
    faktycznylimit = ROZMIAR - 1
    
    if x + 1 <= faktycznylimit:
        kandydaci["prawo"] = (x+1, y)
    
    
    if x - 1 >= 0:
        kandydaci["lewo"] = (x-1, y)
    
    if y + 1 <= faktycznylimit:
        kandydaci["gora"] = (x, y+1)
    
    if y - 1 >= 0:
        kandydaci["dol"] = (x, y-1)
    
    for kandydat in list(kandydaci):
        for przeszkoda in PRZESZKODY:

            if kandydaci[kandydat] == przeszkoda:
                del kandydaci[kandydat]
                break
    return kandydaci
def mapa(x, y):
    xy = []
    lista = []
    odwiedzone = []
    faktycznyrozmiar = ROZMIAR 
    while x < faktycznyrozmiar:
        xy.append((x, y))
        x += 1
        print(f'dodano {x} {y}')
        
    for x, y in xy:
        while y < faktycznyrozmiar:
            lista.append((x, y))
            y += 1
    for pole in lista:
        if pole not in PRZESZKODY:
            odwiedzone.append(pole)
    return odwiedzone
def bfs(x, y):
    kolejka = [(x, y)]
    odwiedzone = [(x, y)]
    rodzic = {}
    while kolejka:
        pole = kolejka.pop(0)
        x, y = pole
        dron = nowy_dron()
        dron['x'] = x
        dron['y'] = y
        wynik = sasiedzi(dron)
        for sasiad in wynik.values():
            if sasiad not in odwiedzone:
                odwiedzone.append(sasiad)
                rodzic[sasiad] = pole
                kolejka.append(sasiad)
    
    return rodzic
def trasa(rodzic, start, cel):
    lista = [cel]
    if cel == start:
        print("Cel to start wiec sie nie ruszam mordo")
        return []
    if cel not in rodzic:
        print("Brak trasy")
        return []

    pole = rodzic[cel]
    while pole != start:
        lista.append(pole)
        pole = rodzic[pole]


    lista.reverse()
    lista.insert(0, start)
    return lista
        
def koszt_kroku(start, cel):
    koszt = 0
    x, y = start
    xs, ys = cel
    if xs > x:
        koszt += 1
    if x > xs:
        koszt += 1
    if ys > y:
        koszt += 3
    if y > ys:
        koszt += 1
    return koszt
def heurystyka(start, cel):
    h = 0
    x,  y = start
    xs, ys = cel
    h += abs(xs-x)
    h += abs(ys-y)
    return h
def a_star(start, cel):
    otwarte = [start]
    g = {start : 0}
    rodzic = {}

    while otwarte:
        najlepsze = otwarte[0]
        for kratka in otwarte:
            kosztkratki = g[kratka] + heurystyka(kratka, cel) 
            kosztnajlepsze = g[najlepsze] + heurystyka(najlepsze, cel)
            if kosztkratki < kosztnajlepsze:
                najlepsze = kratka
        otwarte.remove(najlepsze)
        if najlepsze == cel:
            return rodzic
            break
        x, y = najlepsze
        dron = nowy_dron()
        dron['x'] = x
        dron['y'] = y
        wyniki 2.= sasiedzi(dron)
        for sasiad in wyniki.values():
            koszt = g[najlepsze] + koszt_kroku(najlepsze, sasiad)
            if sasiad not in g:
                otwarte.append(sasiad)
            if sasiad in g:
                if koszt < g[sasiad]:
                    g[sasiad] = koszt
                    rodzic[sasiad] = najlepsze

            else:
                g[sasiad] = koszt
                rodzic[sasiad] = najlepsze
                

    return rodzic


# ---------- MISJA (Ty ustalasz kolejnosc) ----------
dron = nowy_dron()
dron['bateria'] = 8
if lec_do(dron, 4, 2):
    
    ile = odbierz_paczki(dron, (4,2))
    dron['paczki'] += ile
    if lec_do(dron, 0, 0):
        rozladuj(dron)
        print("LOT ZWYKLY: Doleciałem")
    else:
        print("LOT ZWYKLY: Nie udało mi się wrócić")
else:
    print("LOT ZWYKLY: Nie udało sie ;(")
# ---------- ASSERT ----------
assert dron['bateria'] == 2
assert dron['x'] == 4
assert dron['y'] == 2
assert dron['paczki'] == 3
assert dron['dostarczone'] == 0
assert len(dron['historia']) == 7


# -------------- LIMIT 3 ---------------
LIMIT = 3
dron = nowy_dron()
if lec_do(dron, 4, 2):
    
    ile = odbierz_paczki(dron, (4,2))
    dron['paczki'] += ile
    if lec_do(dron, 0, 0):
        rozladuj(dron)
        print("LOT LIMIT 3: Doleciałem!")
    else:
        print("LOT LIMIT 3: Nie udało się wrócić ;(")


else:
    print("LOT LIMIT 3: Nie udało sie ;(")

assert dron['bateria'] == 88
assert dron['x'] == 0
assert dron['y'] == 0
assert dron['paczki'] == 0
assert dron['dostarczone'] == 3
assert len(dron['historia']) == 13
# -------------- LIMIT 2 ---------------
LIMIT = 2
dron = nowy_dron()
if lec_do(dron, 4, 2):
    
    ile = odbierz_paczki(dron, (4,2))
    dron['paczki'] += ile
    if lec_do(dron, 0, 0):
        rozladuj(dron)
        print("LOT LIMIT 2: Doleciałem!")
    else:
        print("LOT LIMIT 2: Nie udało się wrócić ;(")


else:
    print("LOT LIMIT 2: Nie udało sie ;(")

assert dron['bateria'] == 88
assert dron['x'] == 0
assert dron['y'] == 0
assert dron['paczki'] == 0
assert dron['dostarczone'] == 0
assert len(dron['historia']) == 13

# ---------- PODWOJNY ODBIOR ---------
LIMIT = 5
dron = nowy_dron()
if lec_do(dron, 4, 2):
    ile = odbierz_paczki(dron, (4, 2))
    ile += odbierz_paczki(dron, (3, 2))
    assert ile == 3
    ile2 = odbierz_paczki(dron, (4, 2))
    assert ile2 == 0
    dron['paczki'] += ile
    dron['paczki'] += ile2
    rozladuj(dron)
    assert dron['dostarczone'] == 0
    assert dron['paczki'] == 3
    if lec_do(dron, 0, 0):
        rozladuj(dron)
        rozladuj(dron)
        assert dron['dostarczone'] == 3
        print("Wrócono i rozładowano")
    else: print("Nie wrócono")
else: print("Nie doleciano")

assert dron['paczki'] == 0
assert dron['x'] == 0
assert dron['y'] == 0
assert dron['dostarczone'] == 3
assert len(dron['historia']) == 13

# ---------- niedolot ---------
LIMIT = 5
dron = nowy_dron()

result = lec_do(dron, 2, 2)
assert result == False

print("Nie doleciano")
assert dron['bateria'] == 100
assert dron['paczki'] == 0
assert dron['x'] == 0
assert dron['y'] == 0
assert dron['dostarczone'] == 0
assert len(dron['historia']) == 1
# ---------- bateria 6 ---------

dron = nowy_dron()
dron['bateria'] = 6
result = lec_do(dron, 4, 2)
assert result == True
assert dron['bateria'] == 0
assert dron['paczki'] == 0
assert dron['x'] == 4
assert dron['y'] == 2
assert dron['dostarczone'] == 0
assert len(dron['historia']) == 7
# ---------- bateria 5 ---------

dron = nowy_dron()
dron['bateria'] = 5
result = lec_do(dron, 4, 2)
assert result == False
assert dron['bateria'] == 5
assert dron['paczki'] == 0
assert dron['x'] == 0
assert dron['y'] == 0
assert dron['dostarczone'] == 0
assert len(dron['historia']) == 1
# ---------- sasiedzi  3 3---------

dron = nowy_dron()
dron['x'] = 3
dron['y'] = 3
wynik = sasiedzi(dron)
assert wynik["prawo"] == (4,3)
assert wynik["gora"] == (3,4)
assert wynik["lewo"] == (2,3)
assert wynik["dol"] == (3,2)
# ---------- sasiedzi 0 0 ---------

dron = nowy_dron()
wynik = sasiedzi(dron)
assert wynik["prawo"] == (1,0)
assert wynik["gora"] == (0,1)
assert "lewo" not in wynik
assert "dol" not in wynik
# ---------- sasiedzi 2 1 ---------

dron = nowy_dron()

dron['x'] = 2
dron['y'] = 1
wynik = sasiedzi(dron)
assert wynik["prawo"] == (3,1)
assert "gora" not in wynik
assert wynik["lewo"] == (1,1)
assert wynik["dol"] == (2,0)
# ---------- Przeszkody wokol ---------
PRZESZKODY = [(2, 2), (3,1) , (1,1) , (2,0)] 
dron = nowy_dron()

dron['x'] = 2
dron['y'] = 1
wynik = sasiedzi(dron)

assert "prawo" not in wynik
assert "gora" not in wynik
assert "lewo" not in wynik
assert "dol" not in wynik
# ---------- Przeszkody wokol ---------
PRZESZKODY = [(2, 2)]
ROZMIAR = 4 
dron = nowy_dron()

dron['x'] = 3
dron['y'] = 3
wynik = sasiedzi(dron)

assert "prawo" not in wynik
assert "gora" not in wynik
assert wynik["lewo"] == (2, 3)
assert wynik["dol"]== (3, 2)

# ---------- Nie rusza ---------
PRZESZKODY = [(2, 2)]
ROZMIAR = 4 
dron = nowy_dron()

dron['x'] = 3
dron['y'] = 3
wynik = sasiedzi(dron)

assert dron['x'] == 3
assert dron['y'] == 3
assert len(dron['historia']) == 1
assert dron['bateria'] == 100
assert "prawo" not in wynik
assert "gora" not in wynik
assert wynik["lewo"] == (2, 3)
assert wynik["dol"]== (3, 2)

# ----------New dron ---------
PRZESZKODY = [(2, 2)]
ROZMIAR = 7
dron = nowy_dron()

dron['x'] = 2
dron['y'] = 1
wynik = sasiedzi(dron)

dron = nowy_dron()
dron['x'] = 6
dron['y'] = 0
wynik1 = sasiedzi(dron)
print(f"Wynik: {wynik}\nWynik2: {wynik1}")



# ---------- WYNIK ----------
rodzic = bfs(0,0)
lecdowynik = lec_do(dron, 6, 0)
assert lecdowynik == True
assert dron['bateria'] == 100
assert len(dron['historia']) == 1
print("pozycja:", dron["x"], dron["y"])
print("bateria:", dron["bateria"])
print("paczki teraz:", dron["paczki"])
print("dostarczone:", dron["dostarczone"])
print("dystans:", len(dron["historia"]) - 1)
print("Wielkość bfs:", len(bfs(0,0)))
print(f"Trasa {trasa(rodzic, (0,0), (0, 0))}")
print(lec_do(dron, 6, 0))
print(heurestyka((1,0), (2,2)))