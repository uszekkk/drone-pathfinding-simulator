BAZA = (0, 0)
PRZESZKODY = [(2,0)]
PACZKI = {(4, 2): 3}
LIMIT = 3
ROZMIAR = 7


def policz_trase(start_x, start_y, cel_x, cel_y, najpierw_poziomo):
    pola = []
    x = start_x
    y = start_y

    if najpierw_poziomo:
        while x < cel_x:
            x = x + 1
            pola.append((x, y))
        while x > cel_x:
            x = x - 1
            pola.append((x, y))
        while y < cel_y:
            y = y + 1
            pola.append((x, y))
        while y > cel_y:
            y = y - 1
            pola.append((x, y))
    else:
        while y < cel_y:
            y = y + 1
            pola.append((x, y))
        while y > cel_y:
            y = y - 1
            pola.append((x, y))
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
    x = dron['x']
    y = dron['y']
    if (x, y) == (cel_x, cel_y):
        print("Jestesmy juz na starcie")
        return True

    traska, koszt= a_star((x, y), (cel_x, cel_y))

    if traska == []:
        print("Brak dostępnej trasy")
        return False

    traska.pop(0)
    if koszt > dron["bateria"]:
        print("Za malo baterii!")
        return False

    dron["x"] = cel_x
    dron["y"] = cel_y
    dron["bateria"] = dron["bateria"] - koszt
    for pole in traska:
        dron["historia"].append(pole)
    return True


def rozladuj(dron):
    x = dron['x']
    y = dron['y']
    if (x, y) == (0, 0):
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
    if (x, y) == miejsce:
        if (x, y) not in dron['odebrane_miejsca']:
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
        "paczki": 0,
        "dostarczone": 0,
        "historia": [(0, 0)],
        "odebrane_miejsca": []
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
        return [start]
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
    xs, ys = start
    x, y = cel
    kosztx = abs(xs - x)
    koszty = ys - y
    if koszty < 0:
        koszty = abs(3 * koszty)
    else:
        abs(koszty)
    koszt = kosztx + koszty
    return koszt
def heurestyka(start, cel):
    xs, ys = start
    x, y = cel
    kosztx = abs(xs - x)
    koszty = abs(ys - y)

    koszt = kosztx + koszty
    return koszt

def a_star(start, cel):
    kolejka = [start]
    g = {start : 0}
    rodzic = {}

    while kolejka:
        najlepszy = kolejka[0]
        for osoba in kolejka:
            kosztosoba = g[osoba] + heurestyka(osoba, cel)
            kosztnajlepszy = g[najlepszy] + heurestyka(najlepszy, cel)
            if kosztosoba < kosztnajlepszy:
                najlepszy = osoba
        if najlepszy == cel:
            droga = trasa(rodzic, start, cel)
            return droga, g[cel]
        kolejka.remove(najlepszy)
        dron = nowy_dron()
        x, y = najlepszy
        dron['x'] = x
        dron['y'] = y
        wynik = sasiedzi(dron)
        for sasiad in wynik.values():
            kosztsasiad = g[najlepszy] + koszt_kroku(najlepszy, sasiad)
            if sasiad in g:
                if kosztsasiad < g[sasiad]:
                    g[sasiad] = kosztsasiad
                    rodzic[sasiad] = najlepszy
            if sasiad not in g:
                kolejka.append(sasiad)
                rodzic[sasiad] = najlepszy
                g[sasiad] = kosztsasiad

    droga = trasa(rodzic, start, cel)
    if cel not in g:
        return droga, None
    else:
        return droga, g[cel]
def narysuj_trase(droga, koszt):
    
    for y in reversed(range(ROZMIAR)):
        print()
        for x in range(ROZMIAR):
            if (x, y) in droga:
                print("*", end='')
            elif (x, y) in PRZESZKODY:
                print("#", end='')
            else:
                print('.', end='')
    
    print( f"\n Koszt to {koszt}")

        
dron = nowy_dron()
dron['bateria'] = 100
if lec_do(dron, 4, 2):
    ile = odbierz_paczki(dron, (4, 2))
    dron['paczki'] += ile
    if lec_do(dron, 0, 0):
        rozladuj(dron)
        print("LOT ZWYKLY: Doleciałem")
    else:
        print("LOT ZWYKLY: Nie udało mi się wrócić")
else:
    print("LOT ZWYKLY: Nie udało sie ;(")

print("pozycja:", dron["x"], dron["y"])
print("bateria:", dron["bateria"])
print("paczki teraz:", dron["paczki"])
print("dostarczone:", dron["dostarczone"])
print("dystans:", len(dron["historia"]) - 1)
print(a_star((0,0), (3,0)))
droga, koszt = a_star((0,0), (3,0))
narysuj_trase(droga, koszt)