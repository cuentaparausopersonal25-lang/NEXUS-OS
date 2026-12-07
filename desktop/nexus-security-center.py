#!/usr/bin/env python3
"""NEXUS Security Center: read-only local security overview for Ubuntu/XFCE."""
from pathlib import Path
import grp, os, pwd, shutil, stat, subprocess, tkinter as tk

BG, PANEL, CYAN, TEXT, MUTED = "#080e1d", "#111c33", "#71d4ff", "#eff6ff", "#a8bad6"

def command(args, timeout=8):
    try:
        result = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout, check=False)
        return result.returncode, result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 127, str(exc)

class SecurityCenter:
    def __init__(self, root):
        self.root = root
        root.title("NEXUS Security Center")
        root.geometry("760x620")
        root.minsize(600, 480)
        root.configure(bg=BG)
        self.build()
        self.refresh()

    def build(self):
        header = tk.Frame(self.root, bg=BG, padx=22, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="NEXUS", bg=BG, fg=CYAN, font=("Segoe UI", 22, "bold")).pack(side="left")
        tk.Label(header, text="SECURITY CENTER", bg=BG, fg=TEXT, font=("Segoe UI", 12, "bold")).pack(side="left", padx=14, pady=(7, 0))
        tk.Label(self.root, text="Resumen local de seguridad · Solo lectura", bg=BG, fg=MUTED, anchor="w").pack(fill="x", padx=24)
        self.summary = tk.Label(self.root, text="Analizando el equipo…", bg=PANEL, fg=CYAN, padx=16, pady=13, anchor="w", font=("Segoe UI", 11, "bold"))
        self.summary.pack(fill="x", padx=20, pady=16)
        panel = tk.Frame(self.root, bg=PANEL, padx=16, pady=12)
        panel.pack(fill="both", expand=True, padx=20)
        self.output = tk.Text(panel, bg="#0b1426", fg=TEXT, insertbackground=TEXT, relief="flat", wrap="word", font=("Segoe UI", 10), padx=12, pady=12)
        self.output.pack(fill="both", expand=True)
        self.output.configure(state="disabled")
        footer = tk.Frame(self.root, bg=BG, padx=20, pady=14)
        footer.pack(fill="x")
        tk.Button(footer, text="↻ Analizar de nuevo", command=self.refresh, bg="#2457a1", fg="white", activebackground="#326fc5", relief="flat", padx=14, pady=8).pack(side="left")
        tk.Label(footer, text="No cambia ajustes ni instala actualizaciones.", bg=BG, fg=MUTED).pack(side="right")

    def refresh(self):
        checks, concerns = [], 0
        code, firewall = command(["ufw", "status"])
        if code == 0 and firewall:
            state = firewall.splitlines()[0].casefold()
            if "active" in state:
                checks.append(("FIREWALL", "UFW está activo.", "OK"))
            elif "inactive" in state:
                checks.append(("FIREWALL", "UFW está instalado, pero aparece inactivo.", "REVISAR"))
                concerns += 1
            else:
                checks.append(("FIREWALL", firewall[:180], "INFO"))
        elif shutil.which("ufw"):
            checks.append(("FIREWALL", "No se pudo consultar UFW: " + firewall[:160], "INFO"))
        else:
            checks.append(("FIREWALL", "UFW no está instalado. Puede existir otro firewall.", "INFO"))

        if shutil.which("apt-get"):
            code, updates = command(["apt-get", "-s", "upgrade"], timeout=20)
            if code == 0:
                count = sum(line.startswith("Inst ") for line in updates.splitlines())
                checks.append(("ACTUALIZACIONES", f"APT informa {count} paquete(s) actualizable(s) en una simulación.", "INFO" if count else "OK"))
                concerns += bool(count)
            else:
                checks.append(("ACTUALIZACIONES", "No se pudo consultar APT: " + updates[:160], "INFO"))
        else:
            checks.append(("ACTUALIZACIONES", "APT no está disponible en este sistema.", "INFO"))

        code, package = command(["dpkg-query", "-W", "-f=" + "$" + "{Status}", "unattended-upgrades"])
        if code == 0 and "install ok installed" in package:
            checks.append(("ACTUALIZACIONES AUTOMÁTICAS", "unattended-upgrades está instalado; esto no confirma su configuración.", "OK"))
        else:
            checks.append(("ACTUALIZACIONES AUTOMÁTICAS", "No se detectó unattended-upgrades.", "INFO"))

        home = Path.home()
        try:
            mode = stat.S_IMODE(home.stat().st_mode)
            if mode & (stat.S_IWGRP | stat.S_IWOTH):
                checks.append(("CARPETA PERSONAL", f"Permisos {mode:04o}: grupo u otros pueden escribir en tu carpeta personal.", "REVISAR"))
                concerns += 1
            else:
                checks.append(("CARPETA PERSONAL", f"Permisos {mode:04o}: sin escritura para grupo ni otros.", "OK"))
        except OSError as exc:
            checks.append(("CARPETA PERSONAL", f"No se pudieron leer permisos: {exc}", "INFO"))

        ssh = home / ".ssh"
        if ssh.exists():
            try:
                mode = stat.S_IMODE(ssh.stat().st_mode)
                if mode & 0o077:
                    checks.append(("SSH", f"~/.ssh tiene permisos {mode:04o}; conviene restringirlos.", "REVISAR"))
                    concerns += 1
                else:
                    checks.append(("SSH", f"~/.ssh tiene permisos {mode:04o}.", "OK"))
                for key in (ssh / "id_ed25519", ssh / "id_rsa"):
                    if key.exists():
                        key_mode = stat.S_IMODE(key.stat().st_mode)
                        if key_mode & 0o077:
                            checks.append(("CLAVE SSH", f"{key.name} tiene permisos {key_mode:04o}; revisá su acceso.", "REVISAR"))
                            concerns += 1
            except OSError as exc:
                checks.append(("SSH", f"No se pudieron leer permisos: {exc}", "INFO"))
        else:
            checks.append(("SSH", "No existe ~/.ssh; no se detectó carpeta de claves SSH.", "INFO"))

        try:
            user = pwd.getpwuid(os.getuid()).pw_name
            groups = [grp.getgrgid(g).gr_name for g in os.getgroups()]
            checks.append(("CUENTA", f"Usuario: {user}. Grupos: {', '.join(groups) or 'ninguno'}.", "INFO"))
        except (KeyError, OSError):
            checks.append(("CUENTA", f"UID actual: {os.getuid()}.", "INFO"))

        self.summary.config(text=f"Análisis terminado · {concerns} punto(s) para revisar" if concerns else "Análisis terminado · Sin alertas básicas detectadas")
        lines = ["NEXUS SECURITY CENTER", "Comprobaciones informativas; no equivalen a una auditoría profesional.", ""]
        for title, detail, status in checks:
            lines.extend([f"[{status}] {title}", detail, ""])
        lines.extend(["IMPORTANTE", "• Este panel no activa el firewall ni modifica permisos.", "• No instala actualizaciones ni cambia servicios.", "• La ausencia de alertas no garantiza que el equipo esté libre de amenazas.", "• Consultá con el administrador antes de cambiar políticas del sistema."])
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", "\n".join(lines))
        self.output.configure(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    SecurityCenter(root)
    root.mainloop()
