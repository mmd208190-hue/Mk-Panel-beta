import tkinter as tk
from tkinter import ttk
import json
import math
import os

APP_NAME = "DOTBHAI PANEL"
CONFIG_FILE = "dotbhai_settings.json"

DEFAULTS = {
    "aim_assist_display": True,
    "radar": True,
    "enemy_alert": True,
    "sensitivity": 75,
    "panel_opacity": 95
}


class DotBhaiPanel:

    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("420x680")
        self.root.configure(bg="#101522")
        self.root.resizable(False, False)

        self.settings = self.load_settings()

        self.build_ui()

    def load_settings(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as file:
                    data = json.load(file)
                return {**DEFAULTS, **data}
            except (OSError, json.JSONDecodeError):
                pass

        return DEFAULTS.copy()

    def save_settings(self):
        try:
            with open(CONFIG_FILE, "w") as file:
                json.dump(self.settings, file, indent=4)
            self.status.config(text="Settings saved successfully!")
        except OSError as error:
            self.status.config(text=f"Save failed: {error}")

    def build_ui(self):
        header = tk.Frame(self.root, bg="#202C40")
        header.pack(fill="x")

        tk.Label(
            header,
            text="DOTBHAI PANEL",
            font=("Arial", 23, "bold"),
            fg="#FF8A32",
            bg="#202C40",
            pady=20
        ).pack()

        tk.Label(
            self.root,
            text="ALL-IN-ONE GAMING DASHBOARD",
            bg="#101522",
            fg="white",
            font=("Arial", 10)
        ).pack(pady=10)

        self.add_toggle("Aim Settings", "aim_assist_display")
        self.add_toggle("Radar Interface", "radar")
        self.add_toggle("Enemy Alert UI", "enemy_alert")

        self.section("SENSITIVITY")

        self.sensitivity = tk.IntVar(
            value=self.settings["sensitivity"]
        )

        tk.Scale(
            self.root,
            from_=0,
            to=100,
            orient="horizontal",
            variable=self.sensitivity,
            bg="#101522",
            fg="white",
            highlightthickness=0,
            troughcolor="#FF8A32",
            command=self.update_sensitivity
        ).pack(fill="x", padx=30)

        self.section("RADAR DISPLAY")

        self.canvas = tk.Canvas(
            self.root,
            width=230,
            height=180,
            bg="#182235",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        self.draw_radar()

        buttons = tk.Frame(self.root, bg="#101522")
        buttons.pack(pady=15)

        tk.Button(
            buttons,
            text="SAVE SETTINGS",
            command=self.save_settings,
            bg="#FF8A32",
            fg="black",
            width=16
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="RESET",
            command=self.reset_settings,
            bg="#34445E",
            fg="white",
            width=10
        ).pack(side="left", padx=5)

        self.status = tk.Label(
            self.root,
            text="Panel Ready",
            bg="#101522",
            fg="#55D6A5"
        )
        self.status.pack(pady=10)

    def section(self, name):
        tk.Label(
            self.root,
            text=name,
            bg="#101522",
            fg="#FF8A32",
            font=("Arial", 12, "bold")
        ).pack(pady=8)

    def add_toggle(self, label, key):
        var = tk.BooleanVar(
            value=self.settings[key]
        )

        def update():
            self.settings[key] = var.get()

        tk.Checkbutton(
            self.root,
            text=label,
            variable=var,
            command=update,
            bg="#101522",
            fg="white",
            selectcolor="#202C40",
            activebackground="#101522",
            activeforeground="white",
            font=("Arial", 11)
        ).pack(anchor="w", padx=35, pady=5)

    def update_sensitivity(self, value):
        self.settings["sensitivity"] = int(float(value))

    def draw_radar(self):
        c = self.canvas
        c.delete("all")

        cx, cy = 115, 90

        for radius in (30, 60, 85):
            c.create_oval(
                cx-radius, cy-radius,
                cx+radius, cy+radius,
                outline="#55D6A5"
            )

        c.create_line(
            cx, 5, cx, 175,
            fill="#34445E"
        )

        c.create_line(
            10, cy, 220, cy,
            fill="#34445E"
        )

        c.create_text(
            cx, cy,
            text="RADAR",
            fill="white",
            font=("Arial", 10, "bold")
        )

    def reset_settings(self):
        self.settings = DEFAULTS.copy()
        self.save_settings()
        self.root.destroy()
        main()

def main():
    root = tk.Tk()
    DotBhaiPanel(root)
    root.mainloop()


if __name__ == "__main__":
    main()
