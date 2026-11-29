# RPG karaktergenerátor

Gothár Máté – GM - F47O4F

## Feladat

A program egy egyszerű RPG-karaktert generál. Kiválasztható a kaszt:
harcos, mágus vagy vadász. A Véletlen beállításnál ezt is a program sorsolja.
Az Új karakter gomb minden kattintásra új nevet, fajt, három 1–10 közötti
tulajdonságot és két, a kaszthoz illő képességet generál.

Az életerő az erőtől függ: 50 + erő × 5, így 55–100 közötti érték lehet.
A Kilépés gombbal vagy az ablak bezárásával lehet kilépni.

## Indítás

Python 3 és működő Tkinter szükséges.

Linuxon: `python3 main.py`

Windows alatt: `python main.py`

PyCharmban a `main.py` fájl futtatása.

## Modulok és függvények

- `tkinter`: az órán tanult grafikus modul. A `Tk` hozza létre az ablakot,
  a `Frame` csoportosítja az elemeket, a `Label` mutatja az adatokat,
  a `Button` pedig a gomb. Az `OptionMenu` a kasztválasztó,
  a `StringVar` tárolja a választást, a `get()` olvassa ki az értékét.
  A `pack()` helyezi el az elemeket,
  a `config()` frissíti a feliratot, a `mainloop()` kezeli az eseményeket.
  A `destroy()` bezárja az ablakot.
- `random`: a bemutatott modul. A `choice()` választja a nevet, a fajt és szükség esetén a kasztot,
  a `randint()` sorsolja a tulajdonságokat, a `sample()` választ két
  különböző képességet.
- `karakter_GM.py`: saját modul. Ebben van a karakter osztálya
  és a generáló függvény.

## Saját kód

- `GMKarakter`: a saját osztály. A `__init__()` megkapja a kasztot,
  kisorsolja a többi adatot, és kiszámolja az életerőt. A képességek kasztonként egy szótárban vannak eltárolva, ebből választ a `sample()`.
- `gm_generalas()`: ha kell, sorsol egy kasztot, majd visszaad egy új
  `GMKarakter` objektumot.
- `gm_megjelenit()`: frissíti az ablakban látható szöveget.
