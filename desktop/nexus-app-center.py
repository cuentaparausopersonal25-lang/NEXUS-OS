#!/usr/bin/env python3
"""NEXUS App Center: curated APT catalog with explicit user confirmation."""
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox, ttk

BG = "#080e1d"
PANEL = "#111c33"
TEXT = "#eff6ff"
MUTED = "#a8bad6"
BLUE = "#4d91ff"
CYAN = "#71d4ff"

APPS = [
    ("Internet", "Firefox", "Navegador web", "firefox"),
    ("Internet", "Thunderbird", "Correo electrónico", "thunderbird"),
    ("Multimedia", "VLC", "Reproductor multimedia", "vlc"),
    ("Multimedia", "Audacity", "Edición de audio", "audacity"),
    ("Diseño", "GIMP", "Edición de imágenes", "gimp"),
    ("Diseño", "Inkscape", "Diseño vectorial", "inkscape"),
    ("Oficina", "LibreOffice Writer", "Documentos de texto", "libreoffice-writer"),
    ("Oficina", "LibreOffice Calc", "Hojas de cálculo", "libreoffice-calc"),
    ("Utilidades", "File Roller", "Gestor de archivos comprimidos", "file-roller"),
    ("Utilidades", "Mousepad", "Editor de texto ligero", "mousepad"),
]

class AppCenter:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS App Center")
        self.root.geometry("900x650")
        self.root.minsize(700, 520)
        self.root.configure(bg=BG)
        self.selected = None
        self.process = None
        self.build()
        self.refresh()

    def build(self):
        outer = tk.Frame(self.root, bg=BG, padx=24, pady=20)
        outer.pack(fill="both", expand=True)
        tk.Label(outer, text="NEXUS OS  /  SOFTWARE", bg=BG, fg=CYAN,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(outer, text="App Center", bg=BG, fg=TEXT,
                 font=("Segoe UI", 27, "bold")).pack(anchor="w", pady=(4, 2))
        tk.Label(outer, text="Catálogo curado de paquetes para Ubuntu · APT",
                 bg=BG, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 15))

        controls = tk.Frame(outer, bg=BG)
        controls.pack(fill="x", pady=(0, 12))
        self.search = tk.StringVar()
        entry = tk.Entry(controls, textvariable=self.search, bg=PANEL, fg=TEXT,
                         insertbackground=TEXT, relief="flat", font=("Segoe UI", 11))
        entry.pack(side="left", fill="x", expand=True, ipady=9, padx=(0, 10))
        entry.insert(0, "")
        self.search.trace_add("write", lambda *_: self.refresh())
        self.category = tk.StringVar(value="Todas")
        combo = ttk.Combobox(controls, textvariable=self.category, state="readonly",
                             values=["Todas", "Internet", "Multimedia", "Diseño", "Oficina", "Utilidades"],
                             width=16)
        combo.pack(side="left")
        combo.bind("<<ComboboxSelected>>", lambda _: self.refresh())

        body = tk.Frame(outer, bg=BG)
        body.pack(fill="both", expand=True)
        left = tk.Frame(body, bg=PANEL, highlightbackground="#263b60", highlightthickness=1)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))
        self.listbox = tk.Listbox(left, bg=PANEL, fg=TEXT, selectbackground="#2457a1",
                                  selectforeground="white", relief="flat",
                                  font=("Segoe UI", 11), activestyle="none",
                                  highlightthickness=0)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.select_app)

        right = tk.Frame(body, bg=PANEL, width=270, highlightbackground="#263b60", highlightthickness=1)
        right.pack(side="right", fill="y")
        right.pack_propagate(False)
        self.name = tk.Label(right, text="Elegí un programa", bg=PANEL, fg=TEXT,
                             font=("Segoe UI", 17, "bold"), wraplength=230)
        self.name.pack(anchor="w", padx=16, pady=(20, 8))
        self.description = tk.Label(right, text="Seleccioná un elemento del catálogo para ver sus detalles.",
                                    bg=PANEL, fg=MUTED, justify="left", wraplength=230)
        self.description.pack(anchor="w", padx=16)
        self.status = tk.Label(right, text="", bg=PANEL, fg=CYAN,
                               font=("Segoe UI", 9, "bold"), wraplength=230)
        self.status.pack(anchor="w", padx=16, pady=14)
        self.install_button = tk.Button(right, text="Instalar programa",
                                         command=self.install_selected, state="disabled",
                                         bg="#2457a1", fg="white", activebackground="#326fc5",
                                         relief="flat", padx=12, pady=10, cursor="hand2")
        self.install_button.pack(fill="x", padx=16, pady=(4, 8))
        tk.Button(right, text="Actualizar catálogo", command=self.refresh,
                  bg="#1b2b48", fg=TEXT, activebackground="#263b60",
                  relief="flat", padx=12, pady=9).pack(fill="x", padx=16)
        tk.Label(right, text="La instalación requiere autorización del sistema.\n"
                 "Se usa APT; NEXUS no instala paquetes en segundo plano.",
                 bg=PANEL, fg=MUTED, justify="left", wraplength=230,
                 font=("Segoe UI", 8)).pack(anchor="w", padx=16, pady=18)

        self.log = tk.Text(outer, height=5, bg="#050a14", fg="#b9d5f5",
                           insertbackground=TEXT, relief="flat", font=("Consolas", 9),
                           state="disabled")
        self.log.pack(fill="x", pady=(12, 0))
        self.write_log("App Center listo. Elegí un programa del catálogo.")

    def write_log(self, text):
        self.log.config(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def installed(self, package):
        if not shutil.which("dpkg-query"):
            return False
        result = subprocess.run(["dpkg-query", "-W", "-f=${Status}", package],
                                capture_output=True, text=True, check=False)
        return result.returncode == 0 and "install ok installed" in result.stdout

    def refresh(self):
        query = self.search.get().strip().lower() if hasattr(self, "search") else ""
        category = self.category.get() if hasattr(self, "category") else "Todas"
        self.visible = []
        self.listbox.delete(0, "end")
        for item in APPS:
            group, name, description, package = item
            if category != "Todas" and category != group:
                continue
            if query and query not in " ".join(item).lower():
                continue
            self.visible.append(item)
            marker = "✓" if self.installed(package) else "＋"
            self.listbox.insert("end", f"{marker}  {name}  ·  {group}")
        self.selected = None
        self.name.config(text="Elegí un programa")
        self.description.config(text=f"{len(self.visible)} programas en esta vista.")
        self.status.config(text="")
        self.install_button.config(state="disabled", text="Instalar programa")

    def select_app(self, _event=None):
        selection = self.listbox.curselection()
        if not selection:
            return
        self.selected = self.visible[selection[0]]
        group, name, description, package = self.selected
        is_installed = self.installed(package)
        self.name.config(text=name)
        self.description.config(text=f"{description}\n\nCategoría: {group}\nPaquete APT: {package}")
        self.status.config(text="YA INSTALADO" if is_installed else "DISPONIBLE PARA INSTALAR",
                           fg="#7ce0b2" if is_installed else CYAN)
        self.install_button.config(state="disabled" if is_installed or self.process else "normal",
                                   text="Ya está instalado" if is_installed else "Instalar programa")

    def install_selected(self):
        if not self.selected or self.process:
            return
        group, name, description, package = self.selected
        if not messagebox.askyesno("Confirmar instalación",
             f"¿Querés instalar {name}?\n\nAPT instalará el paquete '{package}' y sus dependencias. "
             "El sistema puede pedir tu contraseña."):
            return
        if not shutil.which("apt-get") or not shutil.which("pkexec"):
            messagebox.showerror("No disponible",
                "Se necesitan apt-get y pkexec. No se ejecutó ningún comando.")
            return
        try:
            self.process = subprocess.Popen(
                ["pkexec", "apt-get", "install", "-y", "--", package],
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                bufsize=1)
            self.install_button.config(state="disabled", text="Instalando…")
            self.write_log(f"Iniciando instalación autorizada: {package}")
            self.root.after(300, self.poll_install)
        except OSError as exc:
            self.process = None
            self.write_log(f"Error al iniciar: {exc}")
            messagebox.showerror("Error", str(exc))

    def poll_install(self):
        if not self.process:
            return
        line = self.process.stdout.readline() if self.process.stdout else ""
        if line:
            self.write_log(line.rstrip())
        code = self.process.poll()
        if code is None:
            self.root.after(300, self.poll_install)
            return
        self.write_log("Instalación finalizada correctamente." if code == 0
                       else f"La instalación terminó con código {code}.")
        self.process = None
        self.refresh()
        if code == 0:
            messagebox.showinfo("NEXUS App Center", "El proceso de instalación terminó.")
        else:
            messagebox.showwarning("NEXUS App Center",
                                   "No se pudo completar la instalación. Revisá el registro.")


def main():
    root = tk.Tk()
    AppCenter(root)
    root.mainloop()


if __name__ == "__main__":
    main()
