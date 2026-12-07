#!/usr/bin/env python3
"""NEXUS Hub: searchable launcher for the installed NEXUS desktop tools."""
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox

BG, PANEL, LINE, TEXT, MUTED, CYAN, BLUE = "#080e1d", "#111c33", "#263b60", "#eff6ff", "#a8bad6", "#71d4ff", "#2457a1"
APP_DIR = __import__("pathlib").Path.home() / ".local/share/nexus-os"

APPS = [
    ("Archivos", "nexus-files.py", "Explorador de carpetas y documentos", "Sistema"),
    ("Centro de control", "nexus-control-center.py", "Ajustes y accesos del escritorio", "Sistema"),
    ("Monitor del sistema", "nexus-system-monitor.py", "CPU, memoria y almacenamiento", "Sistema"),
    ("Diagnóstico", "nexus-diagnostics.py", "Comprobaciones locales", "Sistema"),
    ("Personalización", "nexus-personalization.py", "Colores y fondos de escritorio", "Sistema"),
    ("Seguridad", "nexus-security-center.py", "Estado de seguridad en solo lectura", "Sistema"),
    ("Energía", "nexus-power.py", "Batería y alimentación", "Sistema"),
    ("Red", "nexus-network.py", "Interfaces y rutas de red", "Sistema"),
    ("Centro de aplicaciones", "nexus-app-center.py", "Catálogo de programas", "Productividad"),
    ("Notas", "nexus-notes.py", "Notas locales", "Productividad"),
    ("Copias de seguridad", "nexus-backup.py", "Crear y verificar archivos ZIP", "Productividad"),
    ("Notificaciones", "nexus-notifications.py", "Bandeja local de avisos", "Productividad"),
    ("Dock", "nexus-dock.py", "Barra de accesos rápidos", "Escritorio"),
    ("Calculadora", "nexus-calculator.py", "Operaciones aritméticas básicas", "Productividad"),
    ("Calendario", "nexus-calendar.py", "Calendario mensual sin conexión", "Productividad"),
    ("Procesos", "nexus-processes.py", "Lista de procesos en solo lectura", "Sistema"),
]

class Hub:
    def __init__(self, root):
        self.root = root
        self.query = tk.StringVar()
        self.category = tk.StringVar(value="Todas")
        root.title("NEXUS Hub")
        root.geometry("900x680")
        root.minsize(650, 500)
        root.configure(bg=BG)
        self.build()
        self.render()

    def build(self):
        header = tk.Frame(self.root, bg=BG, padx=24, pady=20)
        header.pack(fill="x")
        tk.Label(header, text="N", bg="#13284b", fg=CYAN, font=("Segoe UI", 24, "bold"),
                 width=2, padx=10, pady=5).pack(side="left", padx=(0, 14))
        title = tk.Frame(header, bg=BG)
        title.pack(side="left", fill="x", expand=True)
        tk.Label(title, text="NEXUS HUB", bg=BG, fg=CYAN, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(title, text="Tu escritorio, todas tus herramientas.", bg=BG, fg=TEXT,
                 font=("Segoe UI", 20, "bold")).pack(anchor="w")
        search = tk.Frame(self.root, bg=PANEL, padx=14, pady=12)
        search.pack(fill="x", padx=22)
        tk.Entry(search, textvariable=self.query, bg="#0b1426", fg=TEXT, insertbackground=TEXT,
                 relief="flat", font=("Segoe UI", 11)).pack(fill="x", ipady=8)
        self.query.trace_add("write", lambda *_: self.render())
        filters = tk.Frame(self.root, bg=BG, padx=22, pady=10)
        filters.pack(fill="x")
        for label in ("Todas", "Sistema", "Productividad", "Escritorio"):
            tk.Radiobutton(filters, text=label, value=label, variable=self.category,
                           command=self.render, bg=BG, fg=MUTED, selectcolor=PANEL,
                           activebackground=BG, activeforeground=CYAN).pack(side="left", padx=(0, 12))
        self.canvas = tk.Canvas(self.root, bg=BG, highlightthickness=0)
        scroll = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y", padx=(0, 12), pady=8)
        self.canvas.pack(side="left", fill="both", expand=True, padx=(22, 0), pady=8)
        self.cards = tk.Frame(self.canvas, bg=BG)
        self.window = self.canvas.create_window((0, 0), window=self.cards, anchor="nw")
        self.cards.bind("<Configure>", lambda _: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self.window, width=e.width))
        self.root.bind("<Control-f>", lambda _: self.focus_search())
        footer = tk.Label(self.root, text="NEXUS OS 2.2 · Aplicaciones locales · Bajo consumo · Sin servicios en segundo plano",
                          bg=BG, fg=MUTED, font=("Segoe UI", 9))
        footer.pack(fill="x", padx=24, pady=10)

    def focus_search(self):
        for child in self.root.winfo_children():
            if isinstance(child, tk.Frame):
                for item in child.winfo_children():
                    if isinstance(item, tk.Entry):
                        item.focus_set()
                        return

    def launch(self, filename):
        target = APP_DIR / filename
        if not target.is_file():
            messagebox.showwarning("NEXUS Hub", f"La herramienta todavía no está instalada:\n{filename}", parent=self.root)
            return
        try:
            subprocess.Popen(["python3", str(target)], stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        except OSError as exc:
            messagebox.showerror("NEXUS Hub", f"No se pudo abrir la herramienta.\n{exc}", parent=self.root)

    def render(self):
        for child in self.cards.winfo_children():
            child.destroy()
        term = self.query.get().casefold().strip()
        matches = [app for app in APPS if (self.category.get() == "Todas" or app[3] == self.category.get())
                   and (not term or term in " ".join(app).casefold())]
        for index, (name, filename, description, category) in enumerate(matches):
            card = tk.Frame(self.cards, bg=PANEL, highlightbackground=LINE, highlightthickness=1, padx=14, pady=12)
            card.grid(row=index // 2, column=index % 2, sticky="nsew", padx=6, pady=6)
            self.cards.grid_columnconfigure(index % 2, weight=1)
            tk.Label(card, text=name, bg=PANEL, fg=TEXT, font=("Segoe UI", 12, "bold")).pack(anchor="w")
            tk.Label(card, text=description, bg=PANEL, fg=MUTED, font=("Segoe UI", 9),
                     wraplength=330, justify="left").pack(anchor="w", pady=(5, 10))
            available = (APP_DIR / filename).is_file()
            tk.Button(card, text="Abrir" if available else "No instalado",
                      command=lambda f=filename: self.launch(f), state="normal" if available else "disabled",
                      bg=BLUE, fg="white", disabledforeground=MUTED, relief="flat",
                      padx=12, pady=6).pack(anchor="w")
        if not matches:
            tk.Label(self.cards, text="No hay herramientas que coincidan con la búsqueda.",
                     bg=BG, fg=MUTED, font=("Segoe UI", 11)).grid(row=0, column=0, padx=12, pady=24)

if __name__ == "__main__":
    root = tk.Tk()
    Hub(root)
    root.mainloop()
