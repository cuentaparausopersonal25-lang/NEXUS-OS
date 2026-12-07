#!/usr/bin/env python3
"""NEXUS Processes: read-only snapshot of processes from /proc."""
from pathlib import Path
import tkinter as tk
from tkinter import ttk

def snapshot():
    rows=[]
    proc=Path("/proc")
    try: entries=list(proc.iterdir())
    except OSError:return rows
    for p in entries:
        if not p.name.isdigit():continue
        try:
            status={}
            for line in (p/"status").read_text(encoding="utf-8",errors="replace").splitlines():
                if ":" in line:
                    k,v=line.split(":",1);status[k]=v.strip()
            rows.append((int(p.name),status.get("Name","?"),status.get("State","?"),status.get("VmRSS","—"),status.get("Uid","—").split()[0]))
        except (OSError,ValueError):continue
    return sorted(rows,key=lambda x:x[0])
class Processes:
    def __init__(self,root):
        self.root=root;root.title("NEXUS Processes");root.geometry("760x540");root.configure(bg="#080e1d")
        tk.Label(root,text="NEXUS PROCESSES",bg="#080e1d",fg="#71d4ff",font=("Segoe UI",20,"bold")).pack(anchor="w",padx=20,pady=16)
        tk.Label(root,text="Instantánea de procesos en modo solo lectura. No permite finalizar procesos.",bg="#080e1d",fg="#a8bad6").pack(anchor="w",padx=20)
        frame=tk.Frame(root,bg="#111c33");frame.pack(fill="both",expand=True,padx=18,pady=16)
        self.table=ttk.Treeview(frame,columns=("pid","name","state","ram","uid"),show="headings")
        for col,label,width in (("pid","PID",80),("name","Proceso",230),("state","Estado",100),("ram","RAM",150),("uid","UID",100)):
            self.table.heading(col,text=label);self.table.column(col,width=width)
        scroll=ttk.Scrollbar(frame,orient="vertical",command=self.table.yview);self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left",fill="both",expand=True);scroll.pack(side="right",fill="y")
        tk.Button(root,text="↻ Actualizar",command=self.refresh,bg="#2457a1",fg="white",relief="flat",padx=14,pady=8).pack(anchor="w",padx=20,pady=(0,16))
        self.refresh()
    def refresh(self):
        self.table.delete(*self.table.get_children())
        for row in snapshot():self.table.insert("","end",values=row)
if __name__=="__main__":
    root=tk.Tk();Processes(root);root.mainloop()
