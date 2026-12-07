#!/usr/bin/env python3
"""NEXUS System Monitor: lightweight, local-only XFCE system dashboard."""
import platform
import shutil
import time
import tkinter as tk
from tkinter import ttk

BG = "#080e1d"
PANEL = "#111c33"
LINE = "#263b60"
BLUE = "#4d91ff"
CYAN = "#71d4ff"
TEXT = "#eff6ff"
MUTED = "#a8bad6"


def read_cpu():
    try:
        with open("/proc/stat", encoding="utf-8") as stream:
            fields = stream.readline().split()[1:]
        values = [int(value) for value in fields]
        idle = values[3] + (values[4] if len(values) > 4 else 0)
        return sum(values), idle
    except (OSError, ValueError, IndexError):
        return None


def read_memory():
    values = {}
    try:
        with open("/proc/meminfo", encoding="utf-8") as stream:
            for line in stream:
                key, raw = line.split(":", 1)
                if key in ("MemTotal", "MemAvailable"):
                    values[key] = int(raw.strip().split()[0]) * 1024
        total = values["MemTotal"]
        available = values["MemAvailable"]
        return total, max(0, total - available)
    except (OSError, ValueError, KeyError, IndexError):
        return None


def processor_name():
    try:
        with open("/proc/cpuinfo", encoding="utf-8") as stream:
            for line in stream:
                if line.lower().startswith(("model name", "hardware")):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine() or "No disponible"


def human_bytes(amount):
    value = float(amount)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} TB"


class Monitor:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS System Monitor")
        self.root.geometry("760x600")
        self.root.minsize(620, 500)
        self.root.configure(bg=BG)
        self.previous_cpu = read_cpu()
        self.build()
        self.refresh()

    def build(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Nexus.Horizontal.TProgressbar",
                        troughcolor="#1b2b48", background=BLUE,
                        bordercolor="#1b2b48", lightcolor=BLUE,
                        darkcolor=BLUE, thickness=12)
        outer = tk.Frame(self.root, bg=BG, padx=24, pady=22)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="NEXUS OS  /  SYSTEM MONITOR",
                 bg=BG, fg=CYAN, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(outer, text="Estado del sistema",
                 bg=BG, fg=TEXT, font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(5, 2))
        tk.Label(outer, text="Información local · actualización mientras esta ventana está abierta",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 18))

        self.cards = {}
        grid = tk.Frame(outer, bg=BG)
        grid.pack(fill="x")
        for index, (key, title) in enumerate((
            ("cpu", "PROCESADOR"), ("memory", "MEMORIA RAM"),
            ("disk", "ALMACENAMIENTO"), ("system", "SISTEMA")
        )):
            card = tk.Frame(grid, bg=PANEL, highlightbackground=LINE,
                            highlightthickness=1, padx=16, pady=15)
            card.grid(row=index // 2, column=index % 2, sticky="nsew",
                      padx=(0, 8) if index % 2 == 0 else (8, 0),
                      pady=(0, 14))
            grid.grid_columnconfigure(index % 2, weight=1)
            tk.Label(card, text=title, bg=PANEL, fg=CYAN,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            value = tk.Label(card, text="Leyendo...", bg=PANEL, fg=TEXT,
                             font=("Segoe UI", 20, "bold"), wraplength=300,
                             justify="left")
            value.pack(anchor="w", pady=(10, 4))
            detail = tk.Label(card, text="", bg=PANEL, fg=MUTED,
                              font=("Segoe UI", 9), wraplength=310,
                              justify="left")
            detail.pack(anchor="w")
            bar = ttk.Progressbar(card, style="Nexus.Horizontal.TProgressbar",
                                  maximum=100, mode="determinate")
            bar.pack(fill="x", pady=(12, 0))
            self.cards[key] = (value, detail, bar)

        bottom = tk.Frame(outer, bg=BG)
        bottom.pack(fill="x", pady=(6, 0))
        self.updated = tk.Label(bottom, text="",
                                bg=BG, fg=MUTED, font=("Segoe UI", 9))
        self.updated.pack(side="left")
        tk.Button(bottom, text="Actualizar ahora", command=self.refresh,
                  bg="#2457a1", fg="white", activebackground="#326fc5",
                  activeforeground="white", relief="flat", padx=16, pady=9,
                  cursor="hand2").pack(side="right")
        tk.Label(outer, text="NEXUS · Sin servicios en segundo plano · Sin conexión a Internet",
                 bg=BG, fg="#7185a5", font=("Segoe UI", 8)).pack(anchor="w", pady=(18, 0))

    def set_card(self, key, value, detail, percent=None):
        main, sub, bar = self.cards[key]
        main.config(text=value)
        sub.config(text=detail)
        bar["value"] = 0 if percent is None else max(0, min(100, percent))

    def refresh(self):
        current = read_cpu()
        cpu_percent = None
        if current and self.previous_cpu:
            total_delta = current[0] - self.previous_cpu[0]
            idle_delta = current[1] - self.previous_cpu[1]
            if total_delta > 0:
                cpu_percent = max(0, min(100, 100 * (total_delta - idle_delta) / total_delta))
        self.previous_cpu = current

        if cpu_percent is None:
            self.set_card("cpu", "No disponible", processor_name(), 0)
        else:
            self.set_card("cpu", f"{cpu_percent:.0f}%", processor_name(), cpu_percent)

        memory = read_memory()
        if memory:
            total, used = memory
            percent = used * 100 / total if total else 0
            self.set_card("memory", f"{percent:.0f}% usado",
                          f"{human_bytes(used)} de {human_bytes(total)}", percent)
        else:
            self.set_card("memory", "No disponible", "No se pudo leer /proc/meminfo")

        try:
            usage = shutil.disk_usage("/")
            percent = usage.used * 100 / usage.total if usage.total else 0
            self.set_card("disk", f"{percent:.0f}% usado",
                          f"{human_bytes(usage.used)} de {human_bytes(usage.total)} · "
                          f"{human_bytes(usage.free)} libres", percent)
        except OSError:
            self.set_card("disk", "No disponible", "No se pudo consultar el disco raíz")

        self.set_card("system", platform.system() + " " + platform.release(),
                      f"Arquitectura: {platform.machine()}\nEntorno: "
                      f"{__import__('os').environ.get('XDG_CURRENT_DESKTOP', 'No detectado')}",
                      0)
        self.updated.config(text="Actualizado: " + time.strftime("%H:%M:%S"))
        self.root.after(2000, self.refresh)


def main():
    root = tk.Tk()
    Monitor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
