#!/usr/bin/env python3
"""NEXUS Network: local, read-only network diagnostics."""
import socket, subprocess, shutil, tkinter as tk

BG,PANEL,TEXT,MUTED,CYAN="#080e1d","#111c33","#eff6ff","#a8bad6","#71d4ff"

def run(args):
    try:
        p=subprocess.run(args,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=8,check=False)
        return p.returncode,p.stdout.strip()
    except (OSError,subprocess.TimeoutExpired) as e:return 1,str(e)

class Network:
    def __init__(self,root):
        self.root=root; root.title("NEXUS Network"); root.geometry("720x540"); root.configure(bg=BG)
        tk.Label(root,text="NEXUS NETWORK",bg=BG,fg=CYAN,font=("Segoe UI",22,"bold")).pack(anchor="w",padx=22,pady=18)
        self.out=tk.Text(root,bg=PANEL,fg=TEXT,relief="flat",font=("Segoe UI",10),padx=16,pady=16,wrap="word"); self.out.pack(fill="both",expand=True,padx=20,pady=8)
        tk.Button(root,text="↻ Diagnosticar",command=self.refresh,bg="#2457a1",fg="white",relief="flat",padx=14,pady=8).pack(anchor="w",padx=20,pady=12)
        self.refresh()
    def refresh(self):
        lines=["ESTADO DE RED","Información local; no escanea redes ni modifica conexiones.",""]
        try:lines += [f"Nombre del equipo: {socket.gethostname()}",f"IP local detectada: {socket.gethostbyname(socket.gethostname())}"]
        except OSError as e:lines.append(f"No se pudo resolver el nombre local: {e}")
        for tool,args,label in (("ip",["ip","-brief","address"],"Interfaces e IP"),("ip",["ip","route"],"Rutas"),("nmcli",["nmcli","-t","-f","DEVICE,TYPE,STATE,CONNECTION","device"],"NetworkManager")):
            if shutil.which(tool):
                code,out=run(args); lines += ["",label+":",out or ("Sin datos" if code==0 else "No disponible")]
            else:lines += ["",f"{tool}: no está instalado."]
        lines += ["","La información depende de las herramientas presentes en el sistema."]
        self.out.configure(state="normal"); self.out.delete("1.0","end"); self.out.insert("1.0","\n".join(lines)); self.out.configure(state="disabled")

if __name__=="__main__":
    root=tk.Tk(); Network(root); root.mainloop()
