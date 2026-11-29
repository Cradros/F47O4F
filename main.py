import tkinter as tk

from karakter_GM import gm_generalas


def gm_megjelenit():
    karakter = gm_generalas(kaszt.get())
    nev.config(text=karakter.nev)
    leiras.config(text=f"{karakter.faj} · {karakter.kaszt}")
    eredmeny.config(text=(
        f"Erő: {karakter.ero} / 10\n"
        f"Ügyesség: {karakter.ugyesseg} / 10\n"
        f"Intelligencia: {karakter.intelligencia} / 10\n\n"
        f"Életerő: {karakter.eletero}"
    ))
    kepessegek.config(text=" · ".join(karakter.kepessegek))


root = tk.Tk()
root.title("RPG karaktergenerátor")
root.geometry("520x590")
root.minsize(520, 590)

hatter = "#17202b"
kartya = "#243142"
arany = "#e4bf78"
root.config(bg=hatter)

app = tk.Frame(root, bg=hatter, padx=24, pady=20)
app.pack(fill="both", expand=True)

tk.Label(app, text="RPG karaktergenerátor", bg=hatter, fg=arany,
         font=("Arial", 20, "bold")).pack(pady=(0, 14))

valaszto = tk.Frame(app, bg=hatter)
valaszto.pack(fill="x", pady=(0, 16))
tk.Label(valaszto, text="Kaszt:", bg=hatter, fg="white",
         font=("Arial", 11)).pack(side="left")
kaszt = tk.StringVar(value="Véletlen")
menu = tk.OptionMenu(valaszto, kaszt, "Véletlen", "Harcos", "Mágus", "Vadász")
menu.config(bg=kartya, fg="white", activebackground=kartya,
            activeforeground=arany, highlightthickness=0, width=14)
menu["menu"].config(bg=kartya, fg="white")
menu.pack(side="right")

lap = tk.Frame(app, bg=kartya, padx=24, pady=20)
lap.pack(fill="both", expand=True)
nev = tk.Label(lap, text="A következő kalandor", bg=kartya, fg=arany,
               font=("Arial", 22, "bold"))
nev.pack(anchor="w")
leiras = tk.Label(lap, text="Válassz kasztot, és generálj egy karaktert!",
                  bg=kartya, fg="#c3cfdb", font=("Arial", 11))
leiras.pack(anchor="w", pady=(4, 18))
eredmeny = tk.Label(
    lap, text="Erő: –\nÜgyesség: –\nIntelligencia: –\n\nÉleterő: –",
    bg=kartya, fg="white", font=("Arial", 13), justify="left", anchor="w"
)
eredmeny.pack(fill="both", expand=True)
tk.Label(lap, text="KÉPESSÉGEK", bg=kartya, fg=arany,
         font=("Arial", 10, "bold")).pack(anchor="w", pady=(16, 6))
kepessegek = tk.Label(lap, text="–", bg=kartya, fg="white",
                      font=("Arial", 12), wraplength=400, justify="left")
kepessegek.pack(anchor="w")

gombsor = tk.Frame(app, bg=hatter)
gombsor.pack(fill="x", pady=(16, 0))
gomb = tk.Button(gombsor, text="Új karakter", command=gm_megjelenit,
                 bg=arany, fg="#17202b", activebackground="#f3d7a5",
                 font=("Arial", 11, "bold"), padx=20, pady=8, relief="flat")
gomb.pack(side="left")
tk.Button(gombsor, text="Kilépés", command=root.destroy, bg=kartya,
          fg="white", padx=16, pady=8, relief="flat").pack(side="right")

root.mainloop()
