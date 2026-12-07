#!/usr/bin/env python3
"""NEXUS Notifications Center: local notification inbox, no background daemon."""
import json
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, simpledialog

BG, PANEL, CYAN, TEXT, MUTED = "#080e1d", "#111c33", "#71d4ff", "#eff6ff", "#a8bad6"
STORE = Path.home() / ".local" / "share" / "nexus-os" / "notifications.json"


class Notifications:
    def __init__(self, root):
        self.root = root
        root.title("NEXUS Notifications Center")
        root.geometry("760x600")
        root.minsize(560, 420)
        root.configure(bg=BG)
        self.items = self.load()
        self.build()
        self.render()

    def load(self):
        try:
            data = json.loads(STORE.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (OSError, json.JSONDecodeError):
            return []

    def save(self):
        STORE.parent.mkdir(parents=True, exist_ok=True)
        temp = STORE.with_suffix(".tmp")
        temp.write_text(json.dumps(self.items[-200:], ensure_ascii=False, indent=2), encoding="utf-8")
        temp.replace(STORE)

    def build(self):
        head = tk.Frame(self.root, bg=BG, padx=22, pady=18)
        head.pack(fill="x")
        tk.Label(head, text="NEXUS", bg=BG, fg=CYAN, font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(head, text="NOTIFICATIONS", bg=BG, fg=TEXT, font=("Segoe UI", 12, "bold")).pack(side="left", padx=12, pady=(7, 0))
        self.count = tk.Label(self.root, text="", bg=PANEL, fg=CYAN, padx=16, pady=12, anchor="w")
        self.count.pack(fill="x", padx=20, pady=(0, 12))
        area = tk.Frame(self.root, bg=PANEL, padx=12, pady=12)
        area.pack(fill="both", expand=True, padx=20)
        self.listbox = tk.Listbox(area, bg="#0b1426", fg=TEXT, selectbackground="#2457a1",
                                  relief="flat", font=("Segoe UI", 10), activestyle="none")
        self.listbox.pack(fill="both", expand=True)
        buttons = tk.Frame(self.root, bg=BG, padx=20, pady=14)
        buttons.pack(fill="x")
        for label, action in (("Nueva nota", self.add), ("Marcar leída", self.mark_read),
                              ("Eliminar", self.delete), ("Limpiar leídas", self.clear_read)):
            tk.Button(buttons, text=label, command=action, bg="#2457a1", fg="white",
                      relief="flat", padx=10, pady=7).pack(side="left", padx=(0, 7))
        tk.Label(self.root, text="Bandeja local: no intercepta avisos del sistema ni funciona en segundo plano.",
                 bg=BG, fg=MUTED).pack(pady=(0, 12))

    def render(self):
        self.listbox.delete(0, "end")
        unread = sum(not item.get("read", False) for item in self.items)
        self.count.config(text=f"{len(self.items)} aviso(s) · {unread} sin leer")
        for item in reversed(self.items):
            mark = "●" if not item.get("read", False) else "○"
            self.listbox.insert("end", f"{mark}  [{item.get('date', '')}]  {item.get('title', 'Aviso')} — {item.get('body', '')}")

    def selected(self):
        selection = self.listbox.curselection()
        return len(self.items) - 1 - selection[0] if selection else None

    def add(self):
        title = simpledialog.askstring("Nueva notificación", "Título:", parent=self.root)
        if not title:
            return
        body = simpledialog.askstring("Nueva notificación", "Mensaje:", parent=self.root) or ""
        self.items.append({"title": title[:100], "body": body[:500],
                           "date": datetime.now().strftime("%Y-%m-%d %H:%M"), "read": False})
        self.items = self.items[-200:]
        self.save()
        self.render()

    def mark_read(self):
        index = self.selected()
        if index is not None:
            self.items[index]["read"] = True
            self.save()
            self.render()

    def delete(self):
        index = self.selected()
        if index is not None and messagebox.askyesno("Eliminar aviso", "¿Eliminar esta notificación?", parent=self.root):
            self.items.pop(index)
            self.save()
            self.render()

    def clear_read(self):
        if messagebox.askyesno("Limpiar historial", "¿Eliminar todas las notificaciones ya leídas?", parent=self.root):
            self.items = [item for item in self.items if not item.get("read", False)]
            self.save()
            self.render()


if __name__ == "__main__":
    root = tk.Tk()
    Notifications(root)
    root.mainloop()
