#!/usr/bin/env python3
"""NEXUS Control Center: lightweight XFCE settings and system overview."""
import os
import platform
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox

BG = "#080e1d"
PANEL = "#111c33"
LINE = "#263b60"
TEXT = "#eff6ff"
MUTED = "#a8bad6"
CYAN = "#71d4ff"
BLUE = "#286fc4"


def memory_summary():
    try:
        values = {}
        with open("/proc/meminfo", encoding="utf-8") as stream:
            for line in stream:
                key, value = line.split(":", 1)
                if key in ("MemTotal", "MemAvailable"):
                    values[key] = int(value.strip().split()[0])
        total = values["MemTotal"] / 1024
        available = values["MemAvailable"] / 1024
        used = total - available
        return f"{used:.0f} MB usados de {total:.0f} MB"
    except (OSError, KeyError, ValueError):
        return "Información de memoria no disponible"


def launch(command):
    executable = command[0]
    if not shutil.which(executable):
        messagebox.showwarning("NEXUS", f"No se encontró {executable} en este sistema.")
        return
    try:
        subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    except OSError as error:
        messagebox.showerror("NEXUS", f"No se pudo abrir la herramienta.\n{error}")


root = tk.Tk()
root.title("NEXUS Control Center")
root.geometry("760x590")
root.minsize(620, 520)
root.configure(bg=BG)

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=28, pady=(26, 18))
tk.Label(header, text="N", bg="#13284b", fg=CYAN, font=("Segoe UI", 25, "bold"),
         width=3, height=1, padx=8, pady=5).pack(side="left", padx=(0, 16))
titles = tk.Frame(header, bg=BG)
titles.pack(side="left", fill="x")
tk.Label(titles, text="NEXUS CONTROL CENTER", bg=BG, fg=CYAN,
         font=("Segoe UI", 10, "bold")).pack(anchor="w")
tk.Label(titles, text="Todo tu escritorio, en un solo lugar.", bg=BG, fg=TEXT,
         font=("Segoe UI", 20, "bold")).pack(anchor="w")

info = tk.Frame(root, bg=PANEL, highlightbackground=LINE, highlightthickness=1)
info.pack(fill="x", padx=28, pady=8)
tk.Label(info, text="INFORMACIÓN DEL SISTEMA", bg=PANEL, fg=CYAN,
         font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=18, pady=(15, 5))
details = [
    f"Sistema: {platform.system()} {platform.release()}",
    f"Equipo: {platform.machine()}",
    f"Entorno: {os.environ.get('XDG_CURRENT_DESKTOP', 'No detectado')}",
    f"Memoria: {memory_summary()}",
]
for detail in details:
    tk.Label(info, text=detail, bg=PANEL, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", padx=18, pady=2)
tk.Label(info, text="NEXUS es una personalización ligera sobre XFCE; no reemplaza el sistema base.",
         bg=PANEL, fg="#8ca5c8", font=("Segoe UI", 9)).pack(anchor="w", padx=18, pady=(7, 15))

section = tk.Label(root, text="HERRAMIENTAS Y CONFIGURACIÓN", bg=BG, fg=CYAN,
                   font=("Segoe UI", 10, "bold"))
section.pack(anchor="w", padx=30, pady=(18, 8))
grid = tk.Frame(root, bg=BG)
grid.pack(fill="both", expand=True, padx=28)
tools = [
    ("Apariencia", "xfce4-appearance-settings", "Personalizá temas, iconos y fuentes."),
    ("Pantalla", "xfce4-display-settings", "Resolución y monitores."),
    ("Teclado", "xfce4-keyboard-settings", "Distribución y atajos."),
    ("Sonido", "pavucontrol", "Mezclador de audio, si está instalado."),
    ("Archivos", "thunar", "Abrí tus carpetas y documentos."),
    ("Terminal", "xfce4-terminal", "Ejecutá comandos."),
]
for index, (name, executable, description) in enumerate(tools):
    card = tk.Frame(grid, bg=PANEL, highlightbackground=LINE, highlightthickness=1)
    card.grid(row=index // 2, column=index % 2, sticky="nsew", padx=6, pady=6)
    grid.grid_columnconfigure(index % 2, weight=1)
    grid.grid_rowconfigure(index // 2, weight=1)
    tk.Label(card, text=name, bg=PANEL, fg=TEXT, font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=13, pady=(11, 2))
    tk.Label(card, text=description, bg=PANEL, fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w", padx=13)
    tk.Button(card, text="Abrir", command=lambda cmd=executable: launch([cmd]),
              bg=BLUE, fg="white", activebackground="#3c83d4", activeforeground="white",
              relief="flat", padx=12, pady=5, cursor="hand2").pack(anchor="w", padx=13, pady=9)

footer = tk.Label(root, text="NEXUS OS 0.8 · Herramientas opcionales según los programas instalados",
                  bg=BG, fg="#8195b4", font=("Segoe UI", 9))
footer.pack(anchor="w", padx=30, pady=(8, 18))
root.mainloop()
