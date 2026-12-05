#!/usr/bin/env python3
"""NEXUS Dock: optional lightweight launcher and window switcher for XFCE."""
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox

BG = "#080e1d"
PANEL = "#111c33"
BLUE = "#2457a1"
CYAN = "#71d4ff"
TEXT = "#eff6ff"
MUTED = "#a8bad6"


class NexusDock:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS Dock")
        self.root.configure(bg=BG)
        self.root.geometry("760x112")
        self.root.minsize(500, 100)
        self.root.attributes("-topmost", True)
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)
        self.wmctrl = shutil.which("wmctrl")
        self.window_area = tk.Frame(root, bg=BG)
        self.window_area.pack(fill="x", padx=10, pady=(7, 2))
        launchers = tk.Frame(root, bg=PANEL, padx=8, pady=8)
        launchers.pack(fill="x", padx=10, pady=(2, 8))
        tk.Label(launchers, text="NEXUS", bg=PANEL, fg=CYAN,
                 font=("Segoe UI", 12, "bold")).pack(side="left", padx=(4, 12))
        self.add_button(launchers, "Archivos", ["thunar"])
        self.add_button(launchers, "Bienvenida", ["xdg-open", str(__import__("pathlib").Path.home() / ".local/share/nexus-os/welcome.html")])
        self.add_button(launchers, "Configuración", ["xfce4-settings-manager"])
        self.add_button(launchers, "Terminal", ["xfce4-terminal"])
        self.status = tk.Label(launchers, text="", bg=PANEL, fg=MUTED,
                               font=("Segoe UI", 8))
        self.status.pack(side="right", padx=5)
        self.refresh_windows()

    def add_button(self, parent, label, command):
        tk.Button(parent, text=label, command=lambda: self.launch(command),
                  bg=BLUE, fg=TEXT, activebackground="#326fc5",
                  activeforeground=TEXT, relief="flat", padx=10, pady=6).pack(side="left", padx=3)

    def launch(self, command):
        if not shutil.which(command[0]):
            messagebox.showwarning("NEXUS Dock", "No encuentro esta aplicación: " + command[0])
            return
        try:
            subprocess.Popen(command, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        except OSError as exc:
            messagebox.showerror("NEXUS Dock", str(exc))

    def refresh_windows(self):
        for child in self.window_area.winfo_children():
            child.destroy()
        if not self.wmctrl:
            tk.Label(self.window_area, text="Ventanas abiertas: instalá wmctrl para habilitar el selector.",
                     bg=BG, fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w")
            self.status.config(text="Selector de ventanas opcional")
        else:
            try:
                result = subprocess.run([self.wmctrl, "-l"], check=True, capture_output=True,
                                        text=True, timeout=2)
                windows = []
                for line in result.stdout.splitlines():
                    parts = line.split(None, 3)
                    if len(parts) == 4:
                        windows.append((parts[0], parts[3]))
                if windows:
                    for window_id, title in windows[:7]:
                        short_title = title if len(title) <= 28 else title[:25] + "..."
                        tk.Button(self.window_area, text=short_title,
                                  command=lambda wid=window_id: self.activate(wid),
                                  bg=PANEL, fg=TEXT, activebackground=BLUE,
                                  activeforeground=TEXT, relief="flat",
                                  padx=8, pady=4).pack(side="left", padx=2)
                    self.status.config(text=str(len(windows)) + " ventanas")
                else:
                    tk.Label(self.window_area, text="No hay ventanas detectadas",
                             bg=BG, fg=MUTED).pack(anchor="w")
                    self.status.config(text="Listo")
            except (subprocess.SubprocessError, OSError):
                tk.Label(self.window_area, text="No se pudo consultar las ventanas.",
                         bg=BG, fg=MUTED).pack(anchor="w")
                self.status.config(text="Selector no disponible")
        self.root.after(3000, self.refresh_windows)

    def activate(self, window_id):
        try:
            subprocess.run([self.wmctrl, "-ia", window_id], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2)
        except (subprocess.SubprocessError, OSError) as exc:
            messagebox.showerror("NEXUS Dock", "No se pudo activar la ventana.\n" + str(exc))


if __name__ == "__main__":
    root = tk.Tk()
    NexusDock(root)
    root.mainloop()
