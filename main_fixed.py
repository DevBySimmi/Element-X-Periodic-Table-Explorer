import tkinter as tk
from tkinter import ttk
import random
import math
import json
import os

# ELEMENT X — a cinematic, offline periodic-table explorer.
# Built with Python's standard library only (Tkinter).

ELEMENTS_RAW = [
(1,"H","Hydrogen","1.008","Nonmetal",1,1),(2,"He","Helium","4.0026","Noble gas",18,1),
(3,"Li","Lithium","6.94","Alkali metal",1,2),(4,"Be","Beryllium","9.0122","Alkaline earth",2,2),
(5,"B","Boron","10.81","Metalloid",13,2),(6,"C","Carbon","12.011","Nonmetal",14,2),
(7,"N","Nitrogen","14.007","Nonmetal",15,2),(8,"O","Oxygen","15.999","Nonmetal",16,2),
(9,"F","Fluorine","18.998","Halogen",17,2),(10,"Ne","Neon","20.180","Noble gas",18,2),
(11,"Na","Sodium","22.990","Alkali metal",1,3),(12,"Mg","Magnesium","24.305","Alkaline earth",2,3),
(13,"Al","Aluminium","26.982","Post-transition metal",13,3),(14,"Si","Silicon","28.085","Metalloid",14,3),
(15,"P","Phosphorus","30.974","Nonmetal",15,3),(16,"S","Sulfur","32.06","Nonmetal",16,3),
(17,"Cl","Chlorine","35.45","Halogen",17,3),(18,"Ar","Argon","39.948","Noble gas",18,3),
(19,"K","Potassium","39.098","Alkali metal",1,4),(20,"Ca","Calcium","40.078","Alkaline earth",2,4),
(21,"Sc","Scandium","44.956","Transition metal",3,4),(22,"Ti","Titanium","47.867","Transition metal",4,4),
(23,"V","Vanadium","50.942","Transition metal",5,4),(24,"Cr","Chromium","51.996","Transition metal",6,4),
(25,"Mn","Manganese","54.938","Transition metal",7,4),(26,"Fe","Iron","55.845","Transition metal",8,4),
(27,"Co","Cobalt","58.933","Transition metal",9,4),(28,"Ni","Nickel","58.693","Transition metal",10,4),
(29,"Cu","Copper","63.546","Transition metal",11,4),(30,"Zn","Zinc","65.38","Transition metal",12,4),
(31,"Ga","Gallium","69.723","Post-transition metal",13,4),(32,"Ge","Germanium","72.630","Metalloid",14,4),
(33,"As","Arsenic","74.922","Metalloid",15,4),(34,"Se","Selenium","78.971","Nonmetal",16,4),
(35,"Br","Bromine","79.904","Halogen",17,4),(36,"Kr","Krypton","83.798","Noble gas",18,4),
(37,"Rb","Rubidium","85.468","Alkali metal",1,5),(38,"Sr","Strontium","87.62","Alkaline earth",2,5),
(39,"Y","Yttrium","88.906","Transition metal",3,5),(40,"Zr","Zirconium","91.224","Transition metal",4,5),
(41,"Nb","Niobium","92.906","Transition metal",5,5),(42,"Mo","Molybdenum","95.95","Transition metal",6,5),
(43,"Tc","Technetium","[98]","Transition metal",7,5),(44,"Ru","Ruthenium","101.07","Transition metal",8,5),
(45,"Rh","Rhodium","102.91","Transition metal",9,5),(46,"Pd","Palladium","106.42","Transition metal",10,5),
(47,"Ag","Silver","107.87","Transition metal",11,5),(48,"Cd","Cadmium","112.41","Transition metal",12,5),
(49,"In","Indium","114.82","Post-transition metal",13,5),(50,"Sn","Tin","118.71","Post-transition metal",14,5),
(51,"Sb","Antimony","121.76","Metalloid",15,5),(52,"Te","Tellurium","127.60","Metalloid",16,5),
(53,"I","Iodine","126.90","Halogen",17,5),(54,"Xe","Xenon","131.29","Noble gas",18,5),
(55,"Cs","Caesium","132.91","Alkali metal",1,6),(56,"Ba","Barium","137.33","Alkaline earth",2,6),
(57,"La","Lanthanum","138.91","Lanthanide",3,6),(58,"Ce","Cerium","140.12","Lanthanide",4,6),
(59,"Pr","Praseodymium","140.91","Lanthanide",5,6),(60,"Nd","Neodymium","144.24","Lanthanide",6,6),
(61,"Pm","Promethium","[145]","Lanthanide",7,6),(62,"Sm","Samarium","150.36","Lanthanide",8,6),
(63,"Eu","Europium","151.96","Lanthanide",9,6),(64,"Gd","Gadolinium","157.25","Lanthanide",10,6),
(65,"Tb","Terbium","158.93","Lanthanide",11,6),(66,"Dy","Dysprosium","162.50","Lanthanide",12,6),
(67,"Ho","Holmium","164.93","Lanthanide",13,6),(68,"Er","Erbium","167.26","Lanthanide",14,6),
(69,"Tm","Thulium","168.93","Lanthanide",15,6),(70,"Yb","Ytterbium","173.05","Lanthanide",16,6),
(71,"Lu","Lutetium","174.97","Lanthanide",17,6),(72,"Hf","Hafnium","178.49","Transition metal",4,6),
(73,"Ta","Tantalum","180.95","Transition metal",5,6),(74,"W","Tungsten","183.84","Transition metal",6,6),
(75,"Re","Rhenium","186.21","Transition metal",7,6),(76,"Os","Osmium","190.23","Transition metal",8,6),
(77,"Ir","Iridium","192.22","Transition metal",9,6),(78,"Pt","Platinum","195.08","Transition metal",10,6),
(79,"Au","Gold","196.97","Transition metal",11,6),(80,"Hg","Mercury","200.59","Transition metal",12,6),
(81,"Tl","Thallium","204.38","Post-transition metal",13,6),(82,"Pb","Lead","207.2","Post-transition metal",14,6),
(83,"Bi","Bismuth","208.98","Post-transition metal",15,6),(84,"Po","Polonium","[209]","Post-transition metal",16,6),
(85,"At","Astatine","[210]","Halogen",17,6),(86,"Rn","Radon","[222]","Noble gas",18,6),
(87,"Fr","Francium","[223]","Alkali metal",1,7),(88,"Ra","Radium","[226]","Alkaline earth",2,7),
(89,"Ac","Actinium","[227]","Actinide",3,7),(90,"Th","Thorium","232.04","Actinide",4,7),
(91,"Pa","Protactinium","231.04","Actinide",5,7),(92,"U","Uranium","238.03","Actinide",6,7),
(93,"Np","Neptunium","[237]","Actinide",7,7),(94,"Pu","Plutonium","[244]","Actinide",8,7),
(95,"Am","Americium","[243]","Actinide",9,7),(96,"Cm","Curium","[247]","Actinide",10,7),
(97,"Bk","Berkelium","[247]","Actinide",11,7),(98,"Cf","Californium","[251]","Actinide",12,7),
(99,"Es","Einsteinium","[252]","Actinide",13,7),(100,"Fm","Fermium","[257]","Actinide",14,7),
(101,"Md","Mendelevium","[258]","Actinide",15,7),(102,"No","Nobelium","[259]","Actinide",16,7),
(103,"Lr","Lawrencium","[266]","Actinide",17,7),(104,"Rf","Rutherfordium","[267]","Transition metal",4,7),
(105,"Db","Dubnium","[268]","Transition metal",5,7),(106,"Sg","Seaborgium","[269]","Transition metal",6,7),
(107,"Bh","Bohrium","[270]","Transition metal",7,7),(108,"Hs","Hassium","[277]","Transition metal",8,7),
(109,"Mt","Meitnerium","[278]","Unknown",9,7),(110,"Ds","Darmstadtium","[281]","Unknown",10,7),
(111,"Rg","Roentgenium","[282]","Unknown",11,7),(112,"Cn","Copernicium","[285]","Transition metal",12,7),
(113,"Nh","Nihonium","[286]","Unknown",13,7),(114,"Fl","Flerovium","[289]","Unknown",14,7),
(115,"Mc","Moscovium","[290]","Unknown",15,7),(116,"Lv","Livermorium","[293]","Unknown",16,7),
(117,"Ts","Tennessine","[294]","Unknown",17,7),(118,"Og","Oganesson","[294]","Noble gas",18,7)
]

COLORS = {
    "Alkali metal":"#ff6b8a", "Alkaline earth":"#ffad66",
    "Transition metal":"#54c8ff", "Post-transition metal":"#6fe0c0",
    "Metalloid":"#b99aff", "Nonmetal":"#8de27e", "Halogen":"#f5dc69",
    "Noble gas":"#ff8ce5", "Lanthanide":"#78aaff", "Actinide":"#b58cff",
    "Unknown":"#9aa5b1"
}
BG = "#05070d"
PANEL = "#0b1220"
MUTED = "#8190a8"
CYAN = "#54e8ff"
WHITE = "#edf6ff"

def electron_shells(z):
    # Aufbau-order shell distribution overview (ground-state exceptions may vary).
    orbitals = [
        (1, 2), (2, 2), (2, 6), (3, 2), (3, 6), (4, 2),
        (3, 10), (4, 6), (5, 2), (4, 10), (5, 6), (6, 2),
        (4, 14), (5, 10), (6, 6), (7, 2), (5, 14), (6, 10), (7, 6)
    ]
    shells = [0] * 7
    remaining = z
    for principal, capacity in orbitals:
        take = min(remaining, capacity)
        shells[principal - 1] += take
        remaining -= take
        if remaining <= 0:
            break
    return " · ".join(str(x) for x in shells if x)

class ElementX:
    def __init__(self, root):
        self.root = root
        self.root.title("ELEMENT X  |  Periodic Table Explorer")
        self.root.geometry("1500x900")
        self.root.minsize(1180, 760)
        self.root.configure(bg=BG)
        self.selected = None
        self.filter_category = "All categories"
        self.tile_widgets = {}
        self.particles = []
        self.build_ui()
        self.animate_particles()
        self.show_element(ELEMENTS_RAW[0])

    def build_ui(self):
        # Header
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=26, pady=(18, 8))
        brand = tk.Frame(header, bg=BG)
        brand.pack(side="left")
        tk.Label(brand, text="E X", font=("Segoe UI", 25, "bold"), fg=CYAN, bg=BG).pack(side="left")
        tk.Label(brand, text="  /  ELEMENT X", font=("Segoe UI", 15, "bold"), fg=WHITE, bg=BG).pack(side="left", pady=(7,0))
        tk.Label(header, text="THE INTERACTIVE PERIODIC ATLAS     •     118 ELEMENTS",
                 font=("Segoe UI", 9, "bold"), fg=MUTED, bg=BG).pack(side="right", pady=12)

        hero = tk.Frame(self.root, bg=BG)
        hero.pack(fill="x", padx=28, pady=(4, 14))
        tk.Label(hero, text="Explore the building blocks of everything.",
                 font=("Segoe UI", 21, "bold"), fg=WHITE, bg=BG).pack(anchor="w")
        tk.Label(hero, text="Select an element to reveal its atomic profile. Search, filter, and discover.",
                 font=("Segoe UI", 10), fg=MUTED, bg=BG).pack(anchor="w", pady=(4,0))

        toolbar = tk.Frame(self.root, bg=BG)
        toolbar.pack(fill="x", padx=28, pady=(0,12))
        self.search_var = tk.StringVar()
        search = tk.Entry(toolbar, textvariable=self.search_var, bg="#111b2c", fg=WHITE,
                          insertbackground=CYAN, relief="flat", font=("Segoe UI", 11), width=29)
        search.pack(side="left", ipady=9, padx=(0,10))
        search.insert(0, "Search name / symbol / atomic no.")
        search.bind("<FocusIn>", lambda e: search.delete(0,"end") if search.get().startswith("Search name") else None)
        self.search_var.trace_add("write", lambda *_: self.refresh_tiles())

        self.filter_var = tk.StringVar(value="All categories")
        choices = ["All categories"] + list(COLORS.keys())
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Dark.TCombobox", fieldbackground="#111b2c", background="#17243a",
                        foreground=WHITE, arrowcolor=CYAN, bordercolor="#24344c")
        combo = ttk.Combobox(toolbar, textvariable=self.filter_var, values=choices,
                             state="readonly", width=23, style="Dark.TCombobox")
        combo.pack(side="left", ipady=5)
        combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_tiles())
        tk.Button(toolbar, text="RESET VIEW", command=self.reset_view, bg="#14283a", fg=CYAN,
                  activebackground="#1b3c52", activeforeground=WHITE, relief="flat",
                  font=("Segoe UI",9,"bold"), padx=16, pady=9, cursor="hand2").pack(side="right")

        content = tk.Frame(self.root, bg=BG)
        content.pack(fill="both", expand=True, padx=26, pady=(0,18))
        left = tk.Frame(content, bg=BG)
        left.pack(side="left", fill="both", expand=True)
        right = tk.Frame(content, bg=PANEL, highlightbackground="#1c3048", highlightthickness=1, width=285)
        right.pack(side="right", fill="y", padx=(16,0))
        right.pack_propagate(False)

        # Periodic table grid
        table_shell = tk.Frame(left, bg="#0a101c", highlightbackground="#203149", highlightthickness=1)
        table_shell.pack(fill="both", expand=True)
        self.table = tk.Frame(table_shell, bg="#0a101c")
        self.table.pack(fill="both", expand=True, padx=8, pady=8)
        for c in range(18):
            self.table.grid_columnconfigure(c, weight=1, uniform="col")
        for r in range(9):
            self.table.grid_rowconfigure(r, weight=1, uniform="row")
        self.refresh_tiles()

        # Legend and footer
        legend = tk.Frame(left, bg=BG)
        legend.pack(fill="x", pady=(10,0))
        for cat, color in COLORS.items():
            item = tk.Frame(legend, bg=BG)
            item.pack(side="left", padx=(0,9))
            tk.Label(item, text="●", fg=color, bg=BG, font=("Segoe UI",8)).pack(side="left")
            tk.Label(item, text=cat, fg=MUTED, bg=BG, font=("Segoe UI",7)).pack(side="left")

        self.detail = right
        self.build_detail_panel()
        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", padx=28, pady=(0,10))
        tk.Label(footer, text="ELEMENT X  •  OFFLINE SCIENCE EXPERIENCE",
                 font=("Segoe UI",8,"bold"), fg="#53627a", bg=BG).pack(side="left")
        self.count_label = tk.Label(footer, text="118 ELEMENTS LOADED", font=("Segoe UI",8,"bold"),
                                    fg=CYAN, bg=BG)
        self.count_label.pack(side="right")
        self.count_label.config(text="118 / 118 ELEMENTS VISIBLE")

    def build_detail_panel(self):
        tk.Label(self.detail, text="ELEMENT PROFILE", font=("Segoe UI",9,"bold"),
                 fg=CYAN, bg=PANEL).pack(anchor="w", padx=18, pady=(20,14))
        self.big_symbol = tk.Label(self.detail, text="H", font=("Segoe UI",64,"bold"),
                                   fg=CYAN, bg=PANEL)
        self.big_symbol.pack(anchor="w", padx=18)
        self.name_label = tk.Label(self.detail, text="Hydrogen", font=("Segoe UI",18,"bold"),
                                   fg=WHITE, bg=PANEL, wraplength=245, justify="left")
        self.name_label.pack(anchor="w", padx=18, pady=(0,3))
        self.category_label = tk.Label(self.detail, text="NONMETAL", font=("Segoe UI",9,"bold"),
                                       fg="#8de27e", bg=PANEL)
        self.category_label.pack(anchor="w", padx=18, pady=(0,16))
        tk.Frame(self.detail, bg="#203149", height=1).pack(fill="x", padx=18, pady=(0,12))
        self.info_labels = {}
        for key, title in [("number","ATOMIC NUMBER"),("mass","ATOMIC MASS"),
                           ("group","GROUP"),("period","PERIOD"),("shells","SHELL DISTRIBUTION")]:
            block = tk.Frame(self.detail, bg=PANEL)
            block.pack(fill="x", padx=18, pady=7)
            tk.Label(block, text=title, font=("Segoe UI",8,"bold"), fg=MUTED, bg=PANEL).pack(anchor="w")
            val = tk.Label(block, text="—", font=("Segoe UI",11,"bold"), fg=WHITE, bg=PANEL)
            val.pack(anchor="w", pady=(2,0))
            self.info_labels[key] = val
        tk.Label(self.detail, text="QUICK FACT", font=("Segoe UI",8,"bold"),
                 fg=CYAN, bg=PANEL).pack(anchor="w", padx=18, pady=(16,5))
        self.fact_label = tk.Label(self.detail, text="Choose any tile on the table.",
                                   font=("Segoe UI",9), fg=MUTED, bg=PANEL,
                                   wraplength=245, justify="left")
        self.fact_label.pack(anchor="w", padx=18)

    def position(self, item):
        z, sym, name, mass, cat, group, period = item
        if 57 <= z <= 71:
            return z - 54, 7
        if 89 <= z <= 103:
            return z - 86, 8
        col = group
        if z == 2: col = 18
        if period in (6,7) and group == 3:
            col = 3
        return col, period

    def refresh_tiles(self):
        for w in self.table.winfo_children():
            w.destroy()
        self.tile_widgets.clear()
        query = self.search_var.get().strip().lower()
        if query.startswith("search name"): query = ""
        category = self.filter_var.get()
        visible = 0
        for item in ELEMENTS_RAW:
            z, sym, name, mass, cat, group, period = item
            if category != "All categories" and cat != category:
                continue
            if query and not (query in name.lower() or query in sym.lower() or query == str(z)):
                continue
            col, row = self.position(item)
            color = COLORS[cat]
            tile = tk.Frame(self.table, bg="#111b2b", highlightbackground="#25364c",
                            highlightthickness=1, cursor="hand2")
            tile.grid(row=row-1, column=col-1, padx=2, pady=2, sticky="nsew")
            tk.Label(tile, text=str(z), font=("Segoe UI",6), fg=MUTED, bg="#111b2b").place(x=3,y=1)
            tk.Label(tile, text=sym, font=("Segoe UI",11,"bold"), fg=color, bg="#111b2b").place(relx=.5,rely=.48,anchor="center")
            tk.Label(tile, text=name, font=("Segoe UI",5), fg="#aab8cc", bg="#111b2b").place(relx=.5,rely=.86,anchor="center")
            for widget in (tile, *tile.winfo_children()):
                widget.bind("<Button-1>", lambda e, data=item: self.show_element(data))
                widget.bind("<Enter>", lambda e, t=tile, c=color: t.configure(bg="#1b2c43", highlightbackground=c))
                widget.bind("<Leave>", lambda e, t=tile: t.configure(bg="#111b2b", highlightbackground="#25364c"))
            self.tile_widgets[z] = tile
            visible += 1
        # During the first UI build, the footer counter is created just after
        # the periodic table. Guard this update until that label exists.
        if hasattr(self, "count_label"):
            self.count_label.config(text=f"{visible} / 118 ELEMENTS VISIBLE")

    def show_element(self, item):
        z, sym, name, mass, cat, group, period = item
        color = COLORS[cat]
        self.selected = item
        self.big_symbol.config(text=sym, fg=color)
        self.name_label.config(text=name)
        self.category_label.config(text=cat.upper(), fg=color)
        self.info_labels["number"].config(text=str(z))
        self.info_labels["mass"].config(text=mass)
        self.info_labels["group"].config(text=str(group))
        self.info_labels["period"].config(text=str(period))
        self.info_labels["shells"].config(text=electron_shells(z))
        self.fact_label.config(text=f"{name} is element {z} on the periodic table. Its category is {cat.lower()}.")
        for n, tile in self.tile_widgets.items():
            if n == z:
                tile.configure(highlightbackground=color, highlightthickness=2, bg="#1b2c43")
            else:
                tile.configure(highlightbackground="#25364c", highlightthickness=1, bg="#111b2b")

    def reset_view(self):
        self.search_var.set("")
        self.filter_var.set("All categories")
        self.show_element(ELEMENTS_RAW[0])
        self.refresh_tiles()

    def animate_particles(self):
        # Discreet animated dust particles in the top header area.
        if not hasattr(self, "particle_canvas"):
            self.particle_canvas = tk.Canvas(self.root, height=2, bg=BG, highlightthickness=0)
        # Animate the tiny accent line with a moving glow marker.
        if not hasattr(self, "glow"):
            self.glow = tk.Label(self.root, text="✦", fg=CYAN, bg=BG, font=("Segoe UI",10))
            self.glow.place(x=20, y=6)
            self.glow_x = 20
            self.glow_dir = 1
        self.glow_x += self.glow_dir * 5
        if self.glow_x > 420 or self.glow_x < 20:
            self.glow_dir *= -1
        self.glow.place(x=self.glow_x, y=6)
        self.root.after(45, self.animate_particles)

if __name__ == "__main__":
    root = tk.Tk()
    app = ElementX(root)
    root.mainloop()
