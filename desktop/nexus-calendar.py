#!/usr/bin/env python3
"""NEXUS Calendar: local monthly calendar without network access."""
import calendar,datetime,tkinter as tk
class CalendarApp:
    def __init__(self,root):
        self.root=root;self.year=datetime.date.today().year;self.month=datetime.date.today().month
        root.title("NEXUS Calendar");root.geometry("440x440");root.configure(bg="#080e1d")
        tk.Label(root,text="NEXUS CALENDAR",bg="#080e1d",fg="#71d4ff",font=("Segoe UI",18,"bold")).pack(pady=16)
        bar=tk.Frame(root,bg="#080e1d");bar.pack(fill="x",padx=20)
        tk.Button(bar,text="◀",command=lambda:self.shift(-1),bg="#2457a1",fg="white",relief="flat").pack(side="left")
        self.heading=tk.Label(bar,bg="#080e1d",fg="#eff6ff",font=("Segoe UI",13,"bold"));self.heading.pack(side="left",expand=True)
        tk.Button(bar,text="▶",command=lambda:self.shift(1),bg="#2457a1",fg="white",relief="flat").pack(side="right")
        self.grid=tk.Frame(root,bg="#111c33",padx=8,pady=8);self.grid.pack(fill="both",expand=True,padx=20,pady=16)
        self.render()
    def shift(self,delta):
        self.month+=delta
        if self.month<1:self.month=12;self.year-=1
        if self.month>12:self.month=1;self.year+=1
        self.render()
    def render(self):
        for w in self.grid.winfo_children():w.destroy()
        self.heading.config(text=f"{calendar.month_name[self.month]} {self.year}")
        for c,name in enumerate(("Lu","Ma","Mi","Ju","Vi","Sá","Do")):
            tk.Label(self.grid,text=name,bg="#111c33",fg="#71d4ff",font=("Segoe UI",10,"bold")).grid(row=0,column=c,sticky="nsew",padx=2,pady=5)
        today=datetime.date.today()
        for r,week in enumerate(calendar.monthcalendar(self.year,self.month),1):
            for c,day in enumerate(week):
                if day:
                    current=self.year==today.year and self.month==today.month and day==today.day
                    tk.Label(self.grid,text=str(day),bg="#2457a1" if current else "#0b1426",fg="white" if current else "#eff6ff",font=("Segoe UI",11,"bold" if current else "normal"),width=4,pady=10).grid(row=r,column=c,sticky="nsew",padx=2,pady=2)
        for c in range(7):self.grid.grid_columnconfigure(c,weight=1)
        for r in range(1,7):self.grid.grid_rowconfigure(r,weight=1)
if __name__=="__main__":
    root=tk.Tk();CalendarApp(root);root.mainloop()
