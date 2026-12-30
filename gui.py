"""
Coloured Tkinter GUI for the Password Strength Checker.
Two separate tabs (windows) at the top:
  Tab 1: Test Password Strength
  Tab 2: Generate Strong Password
"""

import tkinter as tk
from tkinter import ttk, messagebox

from strength import check_strength
from generator import generate_password
from crypto import encrypt_password
from config import MIN_LENGTH, DEFAULT_GENERATE_LENGTH


# ---------- COLOUR THEME ----------
BG_DARK      = "#1e1e2e"   # main window background
BG_PANEL     = "#2a2a40"   # panel / frame background
BG_ENTRY     = "#3a3a55"   # entry / text background
FG_TEXT      = "#e0e0f0"   # normal text
FG_MUTED     = "#9a9ab0"   # muted text
ACCENT       = "#7c5cff"   # purple accent (buttons, tabs)
ACCENT_HOVER = "#9b7dff"
SUCCESS      = "#2ecc71"   # green
WARNING      = "#f1c40f"   # yellow
DANGER       = "#e74c3c"   # red
INFO         = "#3498db"   # blue
BORDER       = "#44446a"

FONT_TITLE   = ("Segoe UI", 16, "bold")
FONT_SECTION = ("Segoe UI", 11, "bold")
FONT_NORMAL  = ("Segoe UI", 10)
FONT_MONO    = ("Consolas", 11)
FONT_BTN     = ("Segoe UI", 10, "bold")


class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("620x560")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_DARK)

        self.generated_password = None

        self.build_header()
        self.build_tabs()
        self.build_test_tab()
        self.build_generate_tab()

        # Show test tab first
        self.show_tab("test")

    # ---------- HEADER ----------
    def build_header(self):
        header = tk.Frame(self.root, bg=BG_DARK)
        header.pack(fill="x", padx=16, pady=(14, 6))

        tk.Label(
            header, text="🔐 Password Strength Checker",
            bg=BG_DARK, fg=FG_TEXT, font=FONT_TITLE
        ).pack(side="left")

        tk.Label(
            header, text="check • generate • encrypt",
            bg=BG_DARK, fg=FG_MUTED, font=("Segoe UI", 9)
        ).pack(side="right", pady=(6, 0))

    # ---------- TAB BAR ----------
    def build_tabs(self):
        self.tab_bar = tk.Frame(self.root, bg=BG_DARK)
        self.tab_bar.pack(fill="x", padx=16, pady=(6, 0))

        self.tab_test_btn = tk.Button(
            self.tab_bar, text="  Test Strength  ",
            bg=BG_PANEL, fg=FG_TEXT, font=FONT_BTN,
            bd=0, padx=14, pady=8, cursor="hand2",
            activebackground=ACCENT, activeforeground="white",
            command=lambda: self.show_tab("test")
        )
        self.tab_test_btn.pack(side="left", padx=(0, 6))

        self.tab_gen_btn = tk.Button(
            self.tab_bar, text="  Generate Password  ",
            bg=BG_PANEL, fg=FG_TEXT, font=FONT_BTN,
            bd=0, padx=14, pady=8, cursor="hand2",
            activebackground=ACCENT, activeforeground="white",
            command=lambda: self.show_tab("generate")
        )
        self.tab_gen_btn.pack(side="left")

        # thin separator line
        tk.Frame(self.root, bg=BORDER, height=1).pack(fill="x", padx=16, pady=(6, 0))

    # ---------- TAB SWITCHING ----------
    def show_tab(self, which):
        # hide both, then show the chosen one
        self.test_frame.pack_forget()
        self.gen_frame.pack_forget()

        if which == "test":
            self.test_frame.pack(fill="both", expand=True, padx=16, pady=12)
            self.tab_test_btn.config(bg=ACCENT, fg="white")
            self.tab_gen_btn.config(bg=BG_PANEL, fg=FG_TEXT)
        else:
            self.gen_frame.pack(fill="both", expand=True, padx=16, pady=12)
            self.tab_gen_btn.config(bg=ACCENT, fg="white")
            self.tab_test_btn.config(bg=BG_PANEL, fg=FG_TEXT)

    # ---------- TAB 1: TEST STRENGTH ----------
    def build_test_tab(self):
        self.test_frame = tk.Frame(self.root, bg=BG_DARK)

        # Panel
        panel = tk.Frame(self.test_frame, bg=BG_PANEL, highlightbackground=BORDER,
                         highlightthickness=1)
        panel.pack(fill="x", pady=(0, 10))

        tk.Label(panel, text="Enter your password", bg=BG_PANEL, fg=FG_TEXT,
                 font=FONT_SECTION).pack(anchor="w", padx=14, pady=(12, 4))

        entry_row = tk.Frame(panel, bg=BG_PANEL)
        entry_row.pack(fill="x", padx=14, pady=(0, 8))

        self.test_entry = tk.Entry(
            entry_row, show="*", bg=BG_ENTRY, fg=FG_TEXT,
            insertbackground=FG_TEXT, font=FONT_MONO,
            relief="flat", bd=0, highlightthickness=1,
            highlightbackground=BORDER, highlightcolor=ACCENT
        )
        self.test_entry.pack(side="left", fill="x", expand=True, ipady=8)

        self.show_var = tk.BooleanVar()
        tk.Checkbutton(
            entry_row, text="Show", variable=self.show_var,
            command=self.toggle_visibility,
            bg=BG_PANEL, fg=FG_MUTED, selectcolor=BG_ENTRY,
            activebackground=BG_PANEL, activeforeground=FG_TEXT,
            font=FONT_NORMAL
        ).pack(side="left", padx=(10, 0))

        # Buttons row
        btn_row = tk.Frame(panel, bg=BG_PANEL)
        btn_row.pack(fill="x", padx=14, pady=(0, 12))

        self.make_button(
            btn_row, "Check Strength", self.check_strength_action,
            bg=ACCENT, hover=ACCENT_HOVER
        ).pack(side="left", padx=(0, 8))

        self.make_button(
            btn_row, "Encrypt Password", self.encrypt_test_password,
            bg=INFO, hover="#4aa8e0"
        ).pack(side="left")

        # Strength meter
        self.strength_label = tk.Label(
            self.test_frame, text="Strength: —", bg=BG_DARK, fg=FG_MUTED,
            font=FONT_SECTION
        )
        self.strength_label.pack(anchor="w", pady=(4, 4))

        # Coloured meter bar
        self.meter_canvas = tk.Canvas(
            self.test_frame, height=18, bg=BG_ENTRY,
            highlightthickness=1, highlightbackground=BORDER
        )
        self.meter_canvas.pack(fill="x", pady=(0, 8))
        self.meter_bar = self.meter_canvas.create_rectangle(
            0, 0, 0, 18, fill=BG_ENTRY, outline=""
        )

        # Suggestions box
        tk.Label(self.test_frame, text="Suggestions", bg=BG_DARK, fg=FG_MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")

        self.suggestion_text = tk.Text(
            self.test_frame, height=5, bg=BG_PANEL, fg=FG_TEXT,
            relief="flat", bd=0, font=FONT_NORMAL,
            highlightthickness=1, highlightbackground=BORDER,
            wrap="word", state="disabled"
        )
        self.suggestion_text.pack(fill="x", pady=(2, 8))

        # Encrypted output
        self.encrypted_display = tk.Label(
            self.test_frame, text="Encrypted: —", bg=BG_DARK, fg=SUCCESS,
            font=("Consolas", 9), wraplength=580, justify="left"
        )
        self.encrypted_display.pack(anchor="w")

    # ---------- TAB 2: GENERATE ----------
    def build_generate_tab(self):
        self.gen_frame = tk.Frame(self.root, bg=BG_DARK)

        panel = tk.Frame(self.gen_frame, bg=BG_PANEL, highlightbackground=BORDER,
                         highlightthickness=1)
        panel.pack(fill="x", pady=(0, 10))

        tk.Label(
            panel, text=f"Password length (minimum {MIN_LENGTH})",
            bg=BG_PANEL, fg=FG_TEXT, font=FONT_SECTION
        ).pack(anchor="w", padx=14, pady=(12, 4))

        row = tk.Frame(panel, bg=BG_PANEL)
        row.pack(fill="x", padx=14, pady=(0, 10))

        self.length_var = tk.StringVar(value=str(DEFAULT_GENERATE_LENGTH))
        length_entry = tk.Entry(
            row, textvariable=self.length_var, width=6,
            bg=BG_ENTRY, fg=FG_TEXT, insertbackground=FG_TEXT,
            font=FONT_MONO, relief="flat", bd=0,
            highlightthickness=1, highlightbackground=BORDER,
            highlightcolor=ACCENT, justify="center"
        )
        length_entry.pack(side="left", ipady=6)

        self.make_button(
            row, "Generate Password", self.generate_action,
            bg=SUCCESS, hover="#45d685"
        ).pack(side="left", padx=(12, 0))

        # Generated output
        tk.Label(self.gen_frame, text="Generated password", bg=BG_DARK,
                 fg=FG_MUTED, font=("Segoe UI", 9, "bold")).pack(anchor="w")

        self.generated_display = tk.Label(
            self.gen_frame, text="—", bg=BG_PANEL, fg=ACCENT,
            font=("Consolas", 15, "bold"), wraplength=580,
            justify="left", padx=12, pady=12,
            highlightthickness=1, highlightbackground=BORDER
        )
        self.generated_display.pack(fill="x", pady=(2, 10))

        # Encrypt button + output
        self.make_button(
            self.gen_frame, "Encrypt Generated Password",
            self.encrypt_generated_password,
            bg=INFO, hover="#4aa8e0"
        ).pack(anchor="w", pady=(0, 8))

        self.gen_encrypted_display = tk.Label(
            self.gen_frame, text="Encrypted: —", bg=BG_DARK, fg=SUCCESS,
            font=("Consolas", 9), wraplength=580, justify="left"
        )
        self.gen_encrypted_display.pack(anchor="w")

    # ---------- BUTTON HELPER ----------
    def make_button(self, parent, text, command, bg, hover):
        btn = tk.Button(
            parent, text=text, command=command,
            bg=bg, fg="white", font=FONT_BTN,
            bd=0, padx=16, pady=8, cursor="hand2",
            activebackground=hover, activeforeground="white",
            relief="flat"
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=hover))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg))
        return btn

    # ---------- ACTIONS ----------
    def toggle_visibility(self):
        self.test_entry.config(show="" if self.show_var.get() else "*")

    def check_strength_action(self):
        password = self.test_entry.get()
        if not password:
            messagebox.showwarning("Input", "Please enter a password to check.")
            return

        score, label, suggestions = check_strength(password)

        # colour based on score
        if score <= 1:
            colour = DANGER
        elif score == 2:
            colour = WARNING
        elif score == 3:
            colour = "#f39c12"
        elif score == 4:
            colour = SUCCESS
        else:
            colour = ACCENT

        self.strength_label.config(
            text=f"Strength: {label}  (score {score}/5)", fg=colour
        )

        # fill meter bar (width = 5 segments)
        self.meter_canvas.update_idletasks()
        total_w = self.meter_canvas.winfo_width()
        filled = int(total_w * (score / 5))
        self.meter_canvas.coords(self.meter_bar, 0, 0, filled, 18)
        self.meter_canvas.itemconfig(self.meter_bar, fill=colour)

        # suggestions
        self.suggestion_text.config(state="normal")
        self.suggestion_text.delete("1.0", tk.END)
        if suggestions:
            self.suggestion_text.insert(tk.END, "\n".join(f"• {s}" for s in suggestions))
        else:
            self.suggestion_text.insert(tk.END, "✅ Looks good! No suggestions.")
        self.suggestion_text.config(state="disabled")

        # reset encrypted display
        self.encrypted_display.config(text="Encrypted: —")

    def encrypt_test_password(self):
        password = self.test_entry.get()
        if not password:
            messagebox.showwarning("Input", "Nothing to encrypt.")
            return
        encrypted = encrypt_password(password)
        self.encrypted_display.config(text=f"Encrypted: {encrypted}")

    def generate_action(self):
        try:
            length = int(self.length_var.get())
        except ValueError:
            messagebox.showerror("Invalid input", "Length must be a number.")
            return

        if length < MIN_LENGTH:
            messagebox.showerror(
                "Too short", f"Password length must be at least {MIN_LENGTH} characters."
            )
            return

        self.generated_password = generate_password(length)
        self.generated_display.config(text=self.generated_password)
        self.gen_encrypted_display.config(text="Encrypted: —")

    def encrypt_generated_password(self):
        if not self.generated_password:
            messagebox.showwarning("Input", "Generate a password first.")
            return
        encrypted = encrypt_password(self.generated_password)
        self.gen_encrypted_display.config(text=f"Encrypted: {encrypted}")


def run():
    root = tk.Tk()
    PasswordApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()