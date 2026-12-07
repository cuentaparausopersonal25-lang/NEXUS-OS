#!/usr/bin/env python3
"""NEXUS Diagnostics: read-only checks for the current desktop session."""
import os
import platform
import shutil
import tkinter as tk
from tkinter import ttk

BG = "#080e1d"
PANEL = "#111c33"
TEXT = "#eff6ff"
MUTED = "#a8bad6"
CYAN = "#71d4ff"


def checks():
    results = []
    def add(name, ok, detail, optional=False):
        results.append((name, "OPCIONAL" if optional and not ok else ("OK" if ok else "REVISAR"), detail, ok or optional))
    add("Entorno de escritorio", bool(os.environ.get("XDG_CURRENT_DESKTOP")),
        os.environ.get("XDG_CURRENT_DESKTOP", "No detectado"))
    add("Sesión XFCE", "xfce" in os.environ.get("XDG_CURRENT_DESKTOP", "").lower()
        or "xfce" in os.environ.get("DESKTOP_SESSION", "").lower(),
        os.environ.get("DESKTOP_SESSION", "No identificada"))
    add("xfconf-query", shutil.which("xfconf-query") is not None,
        shutil.which("xfconf-query") or "No encontrado")
    add("Thunar", shutil.which("thunar") is not None,
        shutil.which("thunar") or "No encontrado")
    add("wmctrl", shutil.which("wmctrl") is not None,
        shutil.which("wmctrl") or "El selector de ventanas del Dock no estará disponible", True)
    add("Python Tkinter", True, "Interfaz gráfica disponible")
    add("Memoria del sistema", os.path.exists("/proc/meminfo"),
        "Lectura de /proc/meminfo disponible" if os.path.exists("/proc/meminfo") else "No se pudo leer")
    add("Información de CPU", os.path.exists("/proc/cpuinfo"),
        "Lectura de /proc/cpuinfo disponible" if os.path.exists("/proc/cpuinfo") else "No se pudo leer")
    try:
        usage = shutil.disk_usage(os.path.expanduser("~"))
        free_gb = usage.free / (1024 ** 3)
        add("Espacio en disco", free_gb >= 1,
            f"{free_gb:.1f} GB libres en el volumen del usuario")
    except OSError as exc:
        add("Espacio en disco", False, str(exc))
    add("Arquitectura", bool(platform.machine()), platform.machine() or "No detectada")
    return results


class Diagnostics:
    def __init__(self, root):
        self.root = root
        root.title("NEXUS Diagnostics")
        root.geometry("700x620")
        root.minsize(560, 480)
        root.configure(bg=BG)
        outer = tk.Frame(root, bg=BG, padx=24, pady=22)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="NEXUS OS  /  DIAGNOSTICS", bg=BG, fg=CYAN,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(outer, text="Revisión del equipo", bg=BG, fg=TEXT,
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(5, 3))
        tk.Label(outer, text="Comprobaciones locales de solo lectura. No cambia configuraciones.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 18))
        self.body = tk.Frame(outer, bg=PANEL, padx=16, pady=12)
        self.body.pack(fill="both", expand=True)
        footer = tk.Frame(outer, bg=BG)
        footer.pack(fill="x", pady=(14, 0))
        self.summary = tk.Label(footer, text="", bg=BG, fg=MUTED,
                                font=("Segoe UI", 9))
        self.summary.pack(side="left")
        tk.Button(footer, text="Volver a revisar", command=self.refresh,
                  bg="#2457a1", fg="white", activebackground="#326fc5",
                  relief="flat", padx=14, pady=9).pack(side="right")
        self.refresh()

    def refresh(self):
        for widget in self.body.winfo_children():
            widget.destroy()
        results = checks()
        passed = sum(1 for _, _, _, ok in results if ok)
        for name, status, detail, ok in results:
            row = tk.Frame(self.body, bg=PANEL, pady=7)
            row.pack(fill="x")
            color = "#7ce0b2" if status == "OK" else ("#71d4ff" if status == "OPCIONAL" else "#ffbd75")
            tk.Label(row, text=status, bg=PANEL, fg=color,
                     width=10, anchor="w", font=("Segoe UI", 9, "bold")).pack(side="left")
            content = tk.Frame(row, bg=PANEL)
            content.pack(side="left", fill="x", expand=True)
            tk.Label(content, text=name, bg=PANEL, fg=TEXT,
                     font=("Segoe UI", 10, "bold")).pack(anchor="w")
            tk.Label(content, text=detail, bg=PANEL, fg=MUTED,
                     font=("Segoe UI", 8), wraplength=430,
                     justify="left").pack(anchor="w")
            tk.Frame(self.body, bg="#263b60", height=1).pack(fill="x")
        self.summary.config(text=f"{passed}/{len(results)} comprobaciones correctas o opcionales")


def main():
    root = tk.Tk()
    Diagnostics(root)
    root.mainloop()


if __name__ == "__main__":
    main()
