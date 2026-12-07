#!/usr/bin/env python3
"""NEXUS Power: read-only battery and power-source information."""
from pathlib import Path
import tkinter as tk

BG,PANEL,TEXT,MUTED,CYAN="#080e1d","#111c33","#eff6ff","#a8bad6","#71d4ff"
ROOT=Path("/sys/class/power_supply")

def read(path):
    try:return path.read_text(encoding="utf-8").strip()
    except (OSError,UnicodeError):return ""

class Power:
    def __init__(self,root):
        self.root=root; root.title("NEXUS Power"); root.geometry("620x480"); root.configure(bg=BG)
        tk.Label(root,text="NEXUS POWER",bg=BG,fg=CYAN,font=("Segoe UI",22,"bold")).pack(anchor="w",padx=22,pady=18)
        self.out=tk.Text(root,bg=PANEL,fg=TEXT,relief="flat",font=("Segoe UI",11),padx=16,pady=16,wrap="word"); self.out.pack(fill="both",expand=True,padx=20,pady=8)
        tk.Button(root,text="↻ Actualizar",command=self.refresh,bg="#2457a1",fg="white",relief="flat",padx=14,pady=8).pack(anchor="w",padx=20,pady=12)
        self.refresh()
    def refresh(self):
        lines=["INFORMACIÓN DE ENERGÍA","Lectura de sensores disponibles; no cambia perfiles ni límites de carga.",""]
        if not ROOT.exists(): lines.append("No se encontró /sys/class/power_supply en este equipo.")
        else:
            devices=[p for p in ROOT.iterdir() if p.is_dir()]
            if not devices:lines.append("No se detectaron dispositivos de energía.")
            for p in devices:
                kind=read(p/"type") or "desconocido"; lines += [p.name, f"Tipo: {kind}"]
                for key,label in (("status","Estado"),("capacity","Carga"),("voltage_now","Voltaje (µV)"),("current_now","Corriente (µA)"),("energy_now","Energía actual (µWh)"),("energy_full","Energía completa (µWh)"),("power_now","Potencia (µW)"),("online","Conectado")):
                    value=read(p/key)
                    if value:lines.append(f"  {label}: {value}"+("%" if key=="capacity" else ""))
                lines.append("")
        self.out.configure(state="normal"); self.out.delete("1.0","end"); self.out.insert("1.0","\n".join(lines)); self.out.configure(state="disabled")

if __name__=="__main__":
    root=tk.Tk(); Power(root); root.mainloop()
