#!/usr/bin/env python3
"""NEXUS Backup: create and inspect ZIP backups of user-selected folders."""
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox
import zipfile

BG,PANEL,TEXT,MUTED,CYAN="#080e1d","#111c33","#eff6ff","#a8bad6","#71d4ff"

class Backup:
    def __init__(self,root):
        self.root=root; root.title("NEXUS Backup"); root.geometry("700x500"); root.configure(bg=BG)
        tk.Label(root,text="NEXUS BACKUP",bg=BG,fg=CYAN,font=("Segoe UI",22,"bold")).pack(anchor="w",padx=22,pady=18)
        tk.Label(root,text="Creá un archivo ZIP de una carpeta elegida. No borra ni mueve los originales.",bg=BG,fg=MUTED,wraplength=640).pack(anchor="w",padx=22)
        self.out=tk.Text(root,bg=PANEL,fg=TEXT,relief="flat",font=("Segoe UI",10),padx=14,pady=14); self.out.pack(fill="both",expand=True,padx=20,pady=14)
        bar=tk.Frame(root,bg=BG); bar.pack(fill="x",padx=20,pady=(0,16))
        tk.Button(bar,text="Crear copia ZIP",command=self.create,bg="#2457a1",fg="white",relief="flat",padx=14,pady=8).pack(side="left",padx=(0,8))
        tk.Button(bar,text="Verificar ZIP",command=self.verify,bg="#2457a1",fg="white",relief="flat",padx=14,pady=8).pack(side="left")
        self.log("Elegí una carpeta para crear una copia comprimida.")
    def log(self,msg):
        self.out.insert("end",msg+"\n"); self.out.see("end")
    def create(self):
        source=filedialog.askdirectory(title="Elegí la carpeta para respaldar")
        if not source:return
        src=Path(source)
        target=filedialog.asksaveasfilename(title="Guardar copia ZIP",defaultextension=".zip",initialfile=f"nexus-backup-{datetime.now():%Y%m%d-%H%M}.zip",filetypes=[("Archivo ZIP","*.zip")])
        if not target:return
        count=0
        destination=Path(target).resolve()
        try:
            with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_DEFLATED) as archive:
                for path in src.rglob("*"):
                    if path.is_symlink() or not path.is_file():continue
                    try:
                        if path.resolve()==destination:continue
                    except OSError:
                        continue
                    try:
                        archive.write(path,path.relative_to(src.parent))
                        count+=1
                    except OSError as exc:self.log(f"Omitido {path}: {exc}")
            self.log(f"Copia creada: {target} · {count} archivo(s)")
        except (OSError,zipfile.BadZipFile) as exc:
            messagebox.showerror("Error al crear copia",str(exc),parent=self.root)
    def verify(self):
        path=filedialog.askopenfilename(title="Elegí una copia ZIP",filetypes=[("Archivo ZIP","*.zip")])
        if not path:return
        try:
            with zipfile.ZipFile(path,"r") as archive:
                bad=archive.testzip()
                self.log(f"Verificación correcta: {len(archive.infolist())} elemento(s)." if bad is None else f"Archivo dañado: {bad}")
        except (OSError,zipfile.BadZipFile) as exc:messagebox.showerror("No se pudo verificar",str(exc),parent=self.root)

if __name__=="__main__":
    root=tk.Tk(); Backup(root); root.mainloop()
