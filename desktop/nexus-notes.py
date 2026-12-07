#!/usr/bin/env python3
"""NEXUS Notes: lightweight local notes saved in the user's data directory."""
import json
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, simpledialog

STORE = Path.home() / ".local/share/nexus-os/notes.json"
BG, PANEL, TEXT, MUTED, CYAN = "#080e1d", "#111c33", "#eff6ff", "#a8bad6", "#71d4ff"

class Notes:
    def __init__(self, root):
        self.root=root; self.root.title("NEXUS Notes"); self.root.geometry("820x600"); self.root.minsize(600,420); root.configure(bg=BG)
        self.notes=self.load(); self.current=None; self.build(); self.render()
    def load(self):
        try:
            data=json.loads(STORE.read_text(encoding="utf-8"))
            return data if isinstance(data,list) else []
        except (OSError,json.JSONDecodeError): return []
    def save(self):
        STORE.parent.mkdir(parents=True,exist_ok=True); tmp=STORE.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.notes[-500:],ensure_ascii=False,indent=2),encoding="utf-8"); tmp.replace(STORE)
    def build(self):
        top=tk.Frame(self.root,bg=BG,padx=18,pady=14); top.pack(fill="x")
        tk.Label(top,text="NEXUS NOTES",bg=BG,fg=CYAN,font=("Segoe UI",20,"bold")).pack(side="left")
        body=tk.Frame(self.root,bg=BG,padx=18,pady=8); body.pack(fill="both",expand=True)
        side=tk.Frame(body,bg=PANEL,padx=8,pady=8); side.pack(side="left",fill="y")
        self.list=tk.Listbox(side,width=25,bg="#0b1426",fg=TEXT,selectbackground="#2457a1",relief="flat",font=("Segoe UI",10))
        self.list.pack(fill="both",expand=True); self.list.bind("<<ListboxSelect>>",self.select)
        tk.Button(side,text="＋ Nueva",command=self.new,bg="#2457a1",fg="white",relief="flat").pack(fill="x",pady=(8,0))
        editor=tk.Frame(body,bg=PANEL,padx=12,pady=12); editor.pack(side="left",fill="both",expand=True,padx=(12,0))
        self.title=tk.Entry(editor,bg="#0b1426",fg=TEXT,insertbackground=TEXT,relief="flat",font=("Segoe UI",13)); self.title.pack(fill="x",pady=(0,10))
        self.text=tk.Text(editor,bg="#0b1426",fg=TEXT,insertbackground=TEXT,relief="flat",wrap="word",font=("Segoe UI",11),padx=10,pady=10); self.text.pack(fill="both",expand=True)
        bar=tk.Frame(editor,bg=PANEL); bar.pack(fill="x",pady=(10,0))
        for label,fn in (("Guardar",self.save_current),("Eliminar",self.delete)): tk.Button(bar,text=label,command=fn,bg="#2457a1",fg="white",relief="flat",padx=12,pady=6).pack(side="left",padx=(0,8))
        tk.Label(self.root,text="Notas locales · máximo 500 · no se sincronizan con la nube",bg=BG,fg=MUTED).pack(pady=(0,12))
    def render(self):
        self.list.delete(0,"end")
        for n in self.notes: self.list.insert("end",n.get("title") or "Sin título")
    def select(self,event=None):
        sel=self.list.curselection()
        if not sel:return
        self.current=sel[0]; n=self.notes[self.current]
        self.title.delete(0,"end"); self.title.insert(0,n.get("title",""))
        self.text.delete("1.0","end"); self.text.insert("1.0",n.get("body",""))
    def new(self):
        self.current=None; self.title.delete(0,"end"); self.text.delete("1.0","end"); self.title.focus_set()
    def save_current(self):
        title=self.title.get().strip()[:120] or "Sin título"; body=self.text.get("1.0","end-1c")[:20000]
        item={"title":title,"body":body,"updated":datetime.now().isoformat(timespec="minutes")}
        if self.current is None:self.notes.append(item); self.current=len(self.notes)-1
        else:self.notes[self.current]=item
        self.notes=self.notes[-500:]; self.current=len(self.notes)-1; self.save(); self.render(); self.list.selection_set(self.current)
    def delete(self):
        if self.current is None:return
        if messagebox.askyesno("Eliminar nota","¿Eliminar esta nota?",parent=self.root):
            self.notes.pop(self.current); self.current=None; self.save(); self.render(); self.new()

if __name__=="__main__":
    root=tk.Tk(); Notes(root); root.mainloop()
