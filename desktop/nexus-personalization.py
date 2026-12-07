#!/usr/bin/env python3
"""NEXUS Personalization: safe per-user XFCE appearance presets."""
import os
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox, ttk

BG = "#080e1d"
PANEL = "#111c33"
TEXT = "#eff6ff"
MUTED = "#a8bad6"
PRESETS = {
    "Ocean Blue": ("#4d91ff", "#71d4ff", "#080e1d", "#111c33"),
    "Violet Pulse": ("#9b7bff", "#d0b8ff", "#100b20", "#211637"),
    "Emerald": ("#36c99a", "#8af0c8", "#071a18", "#102c28"),
    "Crimson": ("#ff6685", "#ffb0c0", "#1c0b13", "#301522"),
}


class Personalization:
    def __init__(self, root):
        self.root = root
        root.title("NEXUS Personalization")
        root.geometry("720x590")
        root.minsize(580, 500)
        root.configure(bg=BG)
        self.preset = tk.StringVar(value="Ocean Blue")
        self.wallpaper = tk.StringVar(value="Aurora")
        self.build()

    def build(self):
        outer = tk.Frame(self.root, bg=BG, padx=26, pady=22)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="NEXUS OS  /  PERSONALIZATION", bg=BG, fg="#71d4ff",
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(outer, text="Hacé tuyo el escritorio", bg=BG, fg=TEXT,
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(6, 4))
        tk.Label(outer, text="Elegí una paleta y un fondo para tu sesión XFCE.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 22))

        card = tk.Frame(outer, bg=PANEL, padx=20, pady=18,
                        highlightbackground="#263b60", highlightthickness=1)
        card.pack(fill="x", pady=(0, 14))
        tk.Label(card, text="PALETA DE COLORES", bg=PANEL, fg="#71d4ff",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        for name, colors in PRESETS.items():
            row = tk.Frame(card, bg=PANEL)
            row.pack(fill="x", pady=6)
            tk.Radiobutton(row, text=name, variable=self.preset, value=name,
                           bg=PANEL, fg=TEXT, selectcolor="#2457a1",
                           activebackground=PANEL, activeforeground=TEXT,
                           font=("Segoe UI", 11)).pack(side="left")
            swatches = tk.Frame(row, bg=PANEL)
            swatches.pack(side="right")
            for color in colors[:2]:
                tk.Label(swatches, bg=color, width=4, height=1).pack(side="left", padx=3)

        card2 = tk.Frame(outer, bg=PANEL, padx=20, pady=18,
                         highlightbackground="#263b60", highlightthickness=1)
        card2.pack(fill="x")
        tk.Label(card2, text="FONDO DE ESCRITORIO", bg=PANEL, fg="#71d4ff",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        combo = ttk.Combobox(card2, textvariable=self.wallpaper, state="readonly",
                             values=["Aurora", "Midnight", "Horizon"], width=24)
        combo.pack(anchor="w", pady=(12, 4))
        tk.Label(card2, text="Los cambios se aplican a tu usuario; no modifican archivos del sistema.",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w", pady=(8, 0))

        bottom = tk.Frame(outer, bg=BG)
        bottom.pack(fill="x", pady=18)
        tk.Button(bottom, text="Aplicar personalización", command=self.apply,
                  bg="#2457a1", fg="white", activebackground="#326fc5",
                  relief="flat", padx=18, pady=11, cursor="hand2").pack(side="right")
        tk.Label(outer, text="NEXUS · Configuración local · Sin root · Sin servicios en segundo plano",
                 bg=BG, fg="#7185a5", font=("Segoe UI", 8)).pack(anchor="w")

    def apply(self):
        if not shutil.which("xfconf-query"):
            messagebox.showerror("XFCE no detectado",
                                 "No se encontró xfconf-query. No se aplicaron cambios.")
            return
        accent, highlight, background, panel = PRESETS[self.preset.get()]
        config_dir = os.path.expanduser("~/.config/gtk-3.0")
        nexus_dir = os.path.expanduser("~/.local/share/nexus-os")
        wallpaper_dir = os.path.expanduser("~/.local/share/backgrounds/nexus")
        os.makedirs(config_dir, exist_ok=True)
        os.makedirs(nexus_dir, exist_ok=True)
        os.makedirs(wallpaper_dir, exist_ok=True)
        css_path = os.path.join(config_dir, "gtk.css")
        if os.path.exists(css_path):
            backup = css_path + ".nexus-backup"
            if not os.path.exists(backup):
                shutil.copy2(css_path, backup)
        css = f"""/* NEXUS Personalization: {self.preset.get()} */
@define-color nexus_bg {background};
@define-color nexus_panel {panel};
@define-color nexus_accent {accent};
@define-color nexus_highlight {highlight};
* {{ -gtk-icon-style: regular; }}
window, dialog, .background {{ background-color: @nexus_bg; color: #eff6ff; }}
headerbar, .titlebar {{ background-color: @nexus_panel; color: #eff6ff; }}
button {{ background-image: none; background-color: @nexus_panel; color: #eff6ff; border: 1px solid @nexus_accent; border-radius: 7px; }}
button:hover, button:checked {{ background-color: @nexus_accent; color: #ffffff; }}
entry, textview, list, treeview {{ background-color: @nexus_panel; color: #eff6ff; }}
selection {{ background-color: @nexus_accent; color: #ffffff; }}
"""
        try:
            with open(css_path, "w", encoding="utf-8") as stream:
                stream.write(css)
            wallpaper_path = os.path.join(wallpaper_dir, "nexus-" + self.wallpaper.get().lower() + ".svg")
            gradients = {
                "Aurora": ("#080e1d", accent, highlight),
                "Midnight": ("#050711", "#17264b", accent),
                "Horizon": ("#10152b", accent, "#f0a6c8"),
            }
            start, middle, end = gradients[self.wallpaper.get()]
            svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{start}"/><stop offset=".58" stop-color="{middle}"/><stop offset="1" stop-color="{end}"/></linearGradient><radialGradient id="r"><stop stop-color="{highlight}" stop-opacity=".55"/><stop offset="1" stop-color="{highlight}" stop-opacity="0"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#g)"/><circle cx="1450" cy="260" r="650" fill="url(#r)"/><path d="M0 900 Q550 500 1050 850 T1920 650 V1080 H0Z" fill="#050914" opacity=".35"/><path d="M0 980 Q620 650 1150 900 T1920 780" fill="none" stroke="{highlight}" stroke-opacity=".35" stroke-width="3"/></svg>'''
            with open(wallpaper_path, "w", encoding="utf-8") as stream:
                stream.write(svg)
            result = subprocess.run(
                ["xfconf-query", "-c", "xfce4-desktop", "-p",
                 "/backdrop/screen0/monitor0/image-path", "-n", "-t", "string",
                 "-s", wallpaper_path],
                capture_output=True, text=True, check=False)
            if result.returncode != 0:
                raise RuntimeError(result.stderr.strip() or "No se pudo aplicar el fondo XFCE")
        except (OSError, RuntimeError) as exc:
            messagebox.showerror("No se pudo aplicar", str(exc))
            return
        messagebox.showinfo("NEXUS Personalization",
            "¡Personalización aplicada!\n\nSi alguna aplicación no actualiza sus colores, cerrala y volvela a abrir.\n"
            "Se guardó una copia de seguridad del tema GTK anterior cuando correspondía.")


def main():
    root = tk.Tk()
    Personalization(root)
    root.mainloop()


if __name__ == "__main__":
    main()
