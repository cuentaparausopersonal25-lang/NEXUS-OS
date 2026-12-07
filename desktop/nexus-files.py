#!/usr/bin/env python3
"""NEXUS Files: lightweight, read-safe Tkinter file browser for the current user."""
from pathlib import Path
import os
import subprocess
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

HOME = Path.home()
BG = "#080e1d"
PANEL = "#111c33"
BLUE = "#4d91ff"
CYAN = "#71d4ff"
TEXT = "#eff6ff"
MUTED = "#a8bad6"


class NexusFiles:
    def __init__(self, root):
        self.root = root
        self.current = HOME
        self.search = tk.StringVar()
        self.view_mode = tk.StringVar(value="Lista")
        self.root.title("NEXUS Files")
        self.root.geometry("900x610")
        self.root.minsize(620, 420)
        self.root.configure(bg=BG)
        self.build()
        self.show_folder(self.current)

    def build(self):
        header = tk.Frame(self.root, bg=BG, padx=18, pady=15)
        header.pack(fill="x")
        tk.Label(header, text="NEXUS", bg=BG, fg=CYAN,
                 font=("Segoe UI", 20, "bold")).pack(side="left")
        tk.Label(header, text="FILES  ·  Explorador ligero", bg=BG, fg=MUTED,
                 font=("Segoe UI", 10)).pack(side="left", padx=12, pady=(7, 0))

        bar = tk.Frame(self.root, bg=PANEL, padx=10, pady=10)
        bar.pack(fill="x", padx=16)
        for label, command in (("⌂ Inicio", self.go_home), ("↑ Subir", self.go_up),
                               ("↻ Actualizar", self.refresh)):
            tk.Button(bar, text=label, command=command, bg="#1c3152", fg=TEXT,
                      activebackground="#28528a", activeforeground=TEXT,
                      relief="flat", padx=10, pady=6).pack(side="left", padx=3)
        self.path_entry = tk.Entry(bar, bg="#0b1426", fg=TEXT, insertbackground=TEXT,
                                   relief="flat", font=("Segoe UI", 10))
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(10, 0), ipady=7)
        self.path_entry.bind("<Return>", self.go_to_path)

        searchbar = tk.Frame(self.root, bg=BG, padx=16, pady=10)
        searchbar.pack(fill="x")
        tk.Label(searchbar, text="Buscar en esta carpeta", bg=BG, fg=MUTED).pack(side="left")
        entry = tk.Entry(searchbar, textvariable=self.search, bg=PANEL, fg=TEXT,
                         insertbackground=TEXT, relief="flat")
        entry.pack(side="left", fill="x", expand=True, padx=(12, 0), ipady=7)
        self.search.trace_add("write", lambda *_: self.refresh())

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        side = tk.Frame(body, bg=PANEL, width=155, padx=8, pady=10)
        side.pack(side="left", fill="y", padx=(0, 8))
        side.pack_propagate(False)
        tk.Label(side, text="FAVORITOS", bg=PANEL, fg=CYAN,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 8))
        for label, folder in (("⌂ Inicio", HOME), ("Escritorio", HOME / "Desktop"),
                              ("Documentos", HOME / "Documents"), ("Descargas", HOME / "Downloads"),
                              ("Imágenes", HOME / "Pictures")):
            tk.Button(side, text=label, command=lambda p=folder: self.show_folder(p),
                      bg=PANEL, fg=TEXT, activebackground="#2457a1",
                      activeforeground="white", relief="flat", anchor="w",
                      padx=6, pady=7).pack(fill="x")
        listing_panel = tk.Frame(body, bg=PANEL, padx=8, pady=8)
        listing_panel.pack(side="left", fill="both", expand=True)
        viewbar = tk.Frame(listing_panel, bg=PANEL)
        viewbar.pack(fill="x", pady=(0, 6))
        tk.Label(viewbar, text="CONTENIDO", bg=PANEL, fg=CYAN,
                 font=("Segoe UI", 9, "bold")).pack(side="left")
        ttk.Combobox(viewbar, textvariable=self.view_mode, state="readonly",
                     values=["Lista", "Cuadrícula"], width=12).pack(side="right")
        self.view_mode.trace_add("write", lambda *_: self.refresh())
        self.listing = ttk.Treeview(listing_panel, columns=("kind", "size"), show="tree headings")
        self.listing.heading("#0", text="Nombre")
        self.listing.heading("kind", text="Tipo")
        self.listing.heading("size", text="Tamaño")
        self.listing.column("#0", width=470)
        self.listing.column("kind", width=130)
        self.listing.column("size", width=120, anchor="e")
        scroll = ttk.Scrollbar(listing_panel, orient="vertical", command=self.listing.yview)
        self.listing.configure(yscrollcommand=scroll.set)
        self.listing.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.listing.bind("<Double-1>", self.open_selected)
        self.listing.bind("<Return>", self.open_selected)
        self.listing.bind("<<TreeviewSelect>>", self.show_info)

        footer = tk.Frame(self.root, bg=BG, padx=18, pady=9)
        footer.pack(fill="x")
        tk.Button(footer, text="+ Nueva carpeta", command=self.new_folder,
                  bg="#2457a1", fg="white", activebackground="#326fc5",
                  relief="flat", padx=12, pady=7).pack(side="left")
        tk.Button(footer, text="ⓘ Información", command=self.show_selected_info, bg="#1c3152", fg=TEXT, relief="flat", padx=10, pady=7).pack(side="left", padx=8)
        self.status = tk.Label(footer, text="Listo", bg=BG, fg=MUTED)
        self.status.pack(side="right")

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#0d172a", fieldbackground="#0d172a",
                        foreground=TEXT, rowheight=30, borderwidth=0)
        style.configure("Treeview.Heading", background="#1c3152", foreground=CYAN,
                        relief="flat")
        style.map("Treeview", background=[("selected", "#2457a1")],
                  foreground=[("selected", "white")])

    def show_folder(self, folder):
        try:
            folder = folder.expanduser().resolve(strict=True)
            if not folder.is_dir():
                raise NotADirectoryError(str(folder))
            self.current = folder
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, str(folder))
            self.refresh()
        except (OSError, RuntimeError) as exc:
            messagebox.showerror("NEXUS Files", f"No se pudo abrir la carpeta.\n{exc}")

    def refresh(self):
        if not hasattr(self, "listing"):
            return
        self.listing.delete(*self.listing.get_children())
        term = self.search.get().casefold()
        try:
            entries = sorted(self.current.iterdir(),
                             key=lambda p: (not p.is_dir(), p.name.casefold()))
            shown = 0
            for item in entries:
                if term and term not in item.name.casefold():
                    continue
                try:
                    is_dir = item.is_dir()
                    size = "—" if is_dir else self.human_size(item.stat().st_size)
                    kind = "Carpeta" if is_dir else (item.suffix[1:].upper() or "Archivo")
                except OSError:
                    size, kind = "—", "Sin acceso"
                prefix = ("▦  " if is_dir else "▤  ") if self.view_mode.get() == "Cuadrícula" else ("📁  " if is_dir else "📄  ")
                self.listing.insert("", "end", iid=str(item), text=prefix + item.name,
                                    values=(kind, size))
                shown += 1
            self.status.config(text=f"{shown} elementos · {self.current}")
        except OSError as exc:
            messagebox.showerror("NEXUS Files", f"No se pudo leer la carpeta.\n{exc}")

    def show_info(self, _event=None):
        item = self.selected_path()
        if item is None:
            return
        try:
            info = item.stat()
            kind = "Carpeta" if item.is_dir() else "Archivo"
            self.status.config(text=f"{kind} · {self.human_size(info.st_size)} · {item.name}")
        except OSError:
            self.status.config(text=f"Sin acceso · {item.name}")

    def show_selected_info(self):
        item = self.selected_path()
        if item is None:
            messagebox.showinfo("NEXUS Files", "Seleccioná un archivo o carpeta primero.")
            return
        try:
            info = item.stat()
            kind = "Carpeta" if item.is_dir() else "Archivo"
            from datetime import datetime
            details = f"Nombre: {item.name}\nTipo: {kind}\nUbicación: {item.parent}\nTamaño: {self.human_size(info.st_size)}\nModificado: {datetime.fromtimestamp(info.st_mtime):%Y-%m-%d %H:%M:%S}"
            messagebox.showinfo("Información del elemento", details)
        except OSError as exc:
            messagebox.showerror("NEXUS Files", f"No se pudo leer la información.\n{exc}")

    @staticmethod
    def human_size(size):
        units = ("B", "KB", "MB", "GB", "TB")
        value = float(size)
        for unit in units:
            if value < 1024 or unit == units[-1]:
                return f"{value:.0f} {unit}" if unit == "B" else f"{value:.1f} {unit}"
            value /= 1024

    def selected_path(self):
        selected = self.listing.selection()
        return Path(selected[0]) if selected else None

    def open_selected(self, _event=None):
        item = self.selected_path()
        if item is None:
            return
        try:
            if item.is_dir():
                self.show_folder(item)
            else:
                subprocess.Popen(["xdg-open", str(item)], stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL, start_new_session=True)
        except OSError as exc:
            messagebox.showerror("NEXUS Files", f"No se pudo abrir el elemento.\n{exc}")

    def go_home(self):
        self.search.set("")
        self.show_folder(HOME)

    def go_up(self):
        if self.current != self.current.parent:
            self.show_folder(self.current.parent)

    def go_to_path(self, _event=None):
        self.search.set("")
        self.show_folder(Path(self.path_entry.get()))

    def new_folder(self):
        name = simpledialog.askstring("Nueva carpeta", "Nombre de la carpeta:", parent=self.root)
        if not name:
            return
        if name in (".", "..") or "/" in name or "\\" in name:
            messagebox.showwarning("Nombre no válido", "Ingresá un nombre de carpeta válido.")
            return
        target = self.current / name
        try:
            target.mkdir()
            self.refresh()
        except OSError as exc:
            messagebox.showerror("NEXUS Files", f"No se pudo crear la carpeta.\n{exc}")


if __name__ == "__main__":
    app = tk.Tk()
    NexusFiles(app)
    app.mainloop()
