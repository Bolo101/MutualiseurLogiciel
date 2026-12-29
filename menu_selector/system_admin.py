#!/usr/bin/env python3
"""
system_admin.py – Gestion du réseau (NetworkManager) et mise à jour de la borne.

Le menu tourne sous l'utilisateur « kiosk » : les commandes passent par
« sudo -n ». Aucun terminal n'est ouvert.
"""
from __future__ import annotations

import ipaddress
import logging
import queue
import re
import subprocess
import threading
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

BG, FG, FIELD = "#161b22", "#f0f6fc", "#0d1117"
NMCLI = ["sudo", "-n", "env", "LC_ALL=C.UTF-8", "nmcli"]
APT = ["sudo", "-n", "env", "DEBIAN_FRONTEND=noninteractive", "LC_ALL=C.UTF-8",
       "apt-get", "-o", "DPkg::Lock::Timeout=300"]

UPDATE_STEPS = [
    ("Réparation d'une mise à jour interrompue",
     ["sudo", "-n", "env", "DEBIAN_FRONTEND=noninteractive",
      "dpkg", "--force-confdef", "--force-confold", "--configure", "-a"]),
    ("Actualisation de la liste des paquets",
     APT + ["-o", "APT::Update::Error-Mode=any", "update"]),
    # dist-upgrade et full-upgrade sont la même opération : une seule passe
    ("Mise à niveau du système",
     APT + ["-y", "-o", "Dpkg::Options::=--force-confdef",
            "-o", "Dpkg::Options::=--force-confold", "dist-upgrade"]),
]


def is_live() -> bool:
    try:
        with open("/proc/cmdline", encoding="utf-8") as fh:
            return "boot=live" in fh.read().split()
    except OSError:
        return False


def split_terse(line: str) -> list[str]:
    """Découpe une ligne « nmcli -t » (les « : » des valeurs sont échappés)."""
    fields, current, escaped = [], "", False
    for char in line:
        if escaped:
            current, escaped = current + char, False
        elif char == "\\":
            escaped = True
        elif char == ":":
            fields.append(current)
            current = ""
        else:
            current += char
    return fields + [current]


def _window(parent: tk.Widget, title: str, width: int, height: int) -> tk.Toplevel:
    win = tk.Toplevel(parent)
    win.title(title)
    win.configure(bg=BG)
    x = max(win.winfo_screenwidth() // 2 - width // 2, 0)
    y = max(win.winfo_screenheight() // 2 - height // 2, 0)
    win.geometry(f"{width}x{height}+{x}+{y}")
    win.attributes("-topmost", True)
    win.wait_visibility()
    win.grab_set()
    return win


def _button(parent: tk.Widget, text: str, command) -> tk.Button:
    return tk.Button(parent, text=text, command=command,
                     font=("DejaVu Sans", 12), padx=10, pady=8)


class NetworkWindow:
    def __init__(self, parent: tk.Widget) -> None:
        self.win = _window(parent, "Réseau", 760, 620)
        self.devices: list[list[str]] = []
        self.busy = False

        self.listbox = tk.Listbox(self.win, height=5, font=("DejaVu Sans", 12),
                                  bg=FIELD, fg=FG, exportselection=False)
        self.listbox.pack(fill="x", padx=20, pady=(20, 8))
        self.listbox.bind("<<ListboxSelect>>", lambda _e: self.show_details())

        self.details = tk.StringVar()
        tk.Label(self.win, textvariable=self.details, bg=BG, fg=FG, justify="left",
                 font=("DejaVu Sans", 12), wraplength=710).pack(anchor="w", padx=20)

        for row_buttons in (
            [("Activer", lambda: self.device_action("connect")),
             ("Désactiver", lambda: self.device_action("disconnect")),
             ("Réseaux Wi-Fi", self.scan_wifi)],
            [("IP automatique (DHCP)", self.set_dhcp),
             ("IP fixe", self.set_static),
             ("Actualiser", self.refresh)],
        ):
            row = tk.Frame(self.win, bg=BG)
            row.pack(fill="x", padx=20, pady=4)
            for text, command in row_buttons:
                _button(row, text, command).pack(side="left", expand=True, fill="x", padx=3)

        self.status = tk.StringVar()
        tk.Label(self.win, textvariable=self.status, bg=BG, fg="#8b949e",
                 font=("DejaVu Sans", 11), wraplength=710).pack(pady=8)
        _button(self.win, "Fermer", self.win.destroy).pack(side="bottom", pady=12)
        self.refresh()

    # ── Exécution sans bloquer l'interface ────────────────────────────────
    def nmcli(self, args: list[str], done, secret: str | None = None) -> None:
        if self.busy:
            return
        self.busy = True
        self.status.set("Veuillez patienter…")
        results: queue.Queue = queue.Queue()
        command = NMCLI + (["--ask"] if secret else []) + args

        def work() -> None:
            try:
                res = subprocess.run(command, capture_output=True, text=True, timeout=90,
                                     input=(secret + "\n") if secret else "")
                results.put((res.returncode, res.stdout, res.stderr))
            except (OSError, subprocess.TimeoutExpired) as exc:
                # Le message d'exception ne contient jamais le mot de passe
                results.put((1, "", str(exc)))

        def poll() -> None:
            if not self.win.winfo_exists():
                return
            try:
                code, out, err = results.get_nowait()
            except queue.Empty:
                self.win.after(100, poll)
                return
            self.busy = False
            self.status.set("")
            if code != 0:
                messagebox.showerror("Réseau", err.strip() or "Échec de la commande.",
                                     parent=self.win)
                return
            done(out)

        threading.Thread(target=work, daemon=True).start()
        poll()

    def selected(self) -> list[str] | None:
        index = self.listbox.curselection()
        if not index:
            messagebox.showinfo("Réseau", "Sélectionnez une interface.", parent=self.win)
            return None
        return self.devices[index[0]]

    def refresh(self) -> None:
        def done(out: str) -> None:
            rows = [split_terse(line) for line in out.splitlines()]
            self.devices = [r for r in rows if len(r) == 4 and r[1] in ("ethernet", "wifi")]
            self.listbox.delete(0, "end")
            for name, kind, state, connection in self.devices:
                label = "Wi-Fi" if kind == "wifi" else "Filaire"
                self.listbox.insert("end", f"{label}  {name}  —  {state}  {connection}")
            self.details.set("" if self.devices else "Aucune interface réseau détectée.")
            if self.devices:
                self.listbox.selection_set(0)
                self.show_details()

        self.nmcli(["-t", "-f", "DEVICE,TYPE,STATE,CONNECTION", "device", "status"], done)

    def show_details(self) -> None:
        index = self.listbox.curselection()
        if not index:
            return
        name = self.devices[index[0]][0]

        def done(out: str) -> None:
            lines = []
            for line in out.splitlines():
                fields = split_terse(line)
                if len(fields) < 2 or not fields[1]:
                    continue
                key = re.sub(r"\[\d+\]", "", fields[0])
                label = {"IP4.ADDRESS": "Adresse", "IP4.GATEWAY": "Passerelle",
                         "IP4.DNS": "DNS"}.get(key)
                if label:
                    lines.append(f"{label} : {':'.join(fields[1:])}")
            self.details.set("\n".join(lines) or "Pas d'adresse IPv4.")

        self.nmcli(["-t", "-f", "IP4.ADDRESS,IP4.GATEWAY,IP4.DNS", "device", "show", name], done)

    def device_action(self, action: str) -> None:
        device = self.selected()
        if device:
            logging.info("Administration : réseau %s %s", action, device[0])
            self.nmcli(["--wait", "30", "device", action, device[0]],
                       lambda _out: self.refresh())

    # ── Wi-Fi ─────────────────────────────────────────────────────────────
    def scan_wifi(self) -> None:
        device = self.selected()
        if not device:
            return
        if device[1] != "wifi":
            messagebox.showinfo("Réseau", "Sélectionnez une interface Wi-Fi.", parent=self.win)
            return

        def done(out: str) -> None:
            networks: dict[str, tuple[int, str]] = {}
            for line in out.splitlines():
                fields = split_terse(line)
                if len(fields) != 3 or not fields[0]:
                    continue
                ssid, signal, security = fields
                strength = int(signal or 0)
                if ssid not in networks or strength > networks[ssid][0]:
                    networks[ssid] = (strength, security)
            self.choose_wifi(device[0], sorted(networks.items(), key=lambda n: -n[1][0]))

        self.nmcli(["-t", "-f", "SSID,SIGNAL,SECURITY", "device", "wifi", "list",
                    "ifname", device[0], "--rescan", "yes"], done)

    def choose_wifi(self, device: str, networks: list) -> None:
        win = _window(self.win, "Réseaux Wi-Fi", 560, 480)
        box = tk.Listbox(win, font=("DejaVu Sans", 12), bg=FIELD, fg=FG)
        box.pack(fill="both", expand=True, padx=20, pady=20)
        for ssid, (signal, security) in networks:
            box.insert("end", f"{ssid}   {signal} %   {security or 'ouvert'}")

        def close() -> None:
            win.destroy()
            self.win.grab_set()

        def connect() -> None:
            index = box.curselection()
            if not index:
                return
            ssid, (_signal, security) = networks[index[0]]
            password = None
            if security:
                password = simpledialog.askstring(
                    "Wi-Fi", f"Mot de passe de « {ssid} »\n(vide si déjà enregistré) :",
                    show="•", parent=win)
                if password is None:
                    return
            close()
            logging.info("Administration : connexion Wi-Fi à %s", ssid)
            self.nmcli(["--wait", "30", "device", "wifi", "connect", ssid, "ifname", device],
                       lambda _out: self.refresh(), secret=password or None)

        _button(win, "Se connecter", connect).pack(pady=4)
        _button(win, "Annuler", close).pack(pady=(4, 16))
        win.protocol("WM_DELETE_WINDOW", close)

    # ── Adressage IPv4 ────────────────────────────────────────────────────
    def connection_name(self) -> str | None:
        device = self.selected()
        if not device:
            return None
        if not device[3]:
            messagebox.showinfo("Réseau", "Activez d'abord cette interface.", parent=self.win)
            return None
        return device[3]

    def apply_ipv4(self, name: str, method: str, address="", gateway="", dns="") -> None:
        logging.info("Administration : IPv4 %s sur %s %s", method, name, address)
        self.nmcli(["connection", "modify", name, "ipv4.method", method,
                    "ipv4.addresses", address, "ipv4.gateway", gateway, "ipv4.dns", dns],
                   lambda _out: self.nmcli(["--wait", "30", "connection", "up", name],
                                           lambda _o: self.refresh()))

    def set_dhcp(self) -> None:
        name = self.connection_name()
        if name:
            self.apply_ipv4(name, "auto")

    def set_static(self) -> None:
        name = self.connection_name()
        if not name:
            return
        ask = lambda text: simpledialog.askstring("IP fixe", text, parent=self.win)
        address = ask("Adresse et préfixe (ex. 192.168.1.50/24) :")
        if not address:
            return
        gateway = ask("Passerelle (vide si aucune) :")
        if gateway is None:
            return
        dns = ask("Serveurs DNS séparés par des espaces (vide si aucun) :")
        if dns is None:
            return
        try:
            if "/" not in address:
                raise ValueError("préfixe manquant (ex. /24)")
            address = str(ipaddress.IPv4Interface(address.strip()))
            gateway = str(ipaddress.IPv4Address(gateway.strip())) if gateway.strip() else ""
            dns = " ".join(str(ipaddress.IPv4Address(d)) for d in dns.replace(",", " ").split())
        except ValueError as exc:
            messagebox.showerror("Réseau", f"Saisie invalide : {exc}", parent=self.win)
            return
        self.apply_ipv4(name, "manual", address, gateway, dns)


class UpdateWindow:
    def __init__(self, parent: tk.Widget) -> None:
        self.win = _window(parent, "Mise à jour de la borne", 820, 620)
        self.lines: queue.Queue = queue.Queue()
        self.running = False

        self.status = tk.StringVar(value="Prêt. La borne doit être connectée au réseau.")
        tk.Label(self.win, textvariable=self.status, bg=BG, fg=FG, wraplength=780,
                 font=("DejaVu Sans", 13, "bold")).pack(pady=(16, 8))

        buttons = tk.Frame(self.win, bg=BG)
        buttons.pack(side="bottom", pady=12)
        self.start_button = _button(buttons, "Lancer la mise à jour", self.start)
        self.start_button.pack(side="left", padx=8)
        self.close_button = _button(buttons, "Fermer", self.close)
        self.close_button.pack(side="left", padx=8)

        self.text = tk.Text(self.win, bg=FIELD, fg=FG, font=("DejaVu Sans Mono", 10),
                            state="disabled", wrap="word")
        self.text.pack(fill="both", expand=True, padx=20)
        self.win.protocol("WM_DELETE_WINDOW", self.close)

    def close(self) -> None:
        # Interrompre dpkg peut rendre le système inutilisable
        if not self.running:
            self.win.destroy()

    def start(self) -> None:
        warning = "Ne coupez pas l'alimentation pendant la mise à jour."
        if is_live():
            warning += ("\n\nMode live : la mise à jour est écrite en mémoire vive, "
                        "sera perdue au redémarrage et peut saturer la mémoire.")
        if not messagebox.askyesno("Mise à jour", warning + "\n\nContinuer ?", parent=self.win):
            return
        self.running = True
        self.start_button.config(state="disabled")
        self.close_button.config(state="disabled")
        threading.Thread(target=self.work, daemon=True).start()
        self.poll()

    def work(self) -> None:
        result = "Mise à jour terminée. Redémarrez la borne."
        for title, command in UPDATE_STEPS:
            self.lines.put(("status", title + "…"))
            logging.info("Mise à jour : %s", title)
            try:
                with subprocess.Popen(command, stdin=subprocess.DEVNULL,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                      text=True, errors="replace") as proc:
                    for line in proc.stdout:
                        self.lines.put(("line", line))
                        logging.info("apt : %s", line.rstrip())
                if proc.returncode != 0:
                    result = f"ÉCHEC : {title} (code {proc.returncode}). Voir le détail."
                    break
            except OSError as exc:
                result = f"ÉCHEC : {exc}"
                break
        logging.info(result)
        self.lines.put(("end", result))

    def poll(self) -> None:
        finished = False
        while not self.lines.empty():
            kind, value = self.lines.get()
            if kind == "line":
                self.text.config(state="normal")
                self.text.insert("end", value)
                self.text.see("end")
                self.text.config(state="disabled")
            else:
                self.status.set(value)
                finished = kind == "end"
        if finished:
            self.running = False
            self.start_button.config(state="normal")
            self.close_button.config(state="normal")
        else:
            self.win.after(100, self.poll)


def open_window(panel: tk.Widget, window_class) -> None:
    """Ouvre une fenêtre modale puis rend la main au panneau d'administration."""
    window = window_class(panel)
    panel.wait_window(window.win)
    if panel.winfo_exists():
        panel.grab_set()