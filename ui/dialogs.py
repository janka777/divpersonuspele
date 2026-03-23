"""Reusable UI dialogs."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk


def show_game_over(message: str) -> None:
    messagebox.showinfo("Spēles beigas", message)


def show_error(message: str) -> None:
    messagebox.showerror("Kļūda", message)


def show_experiment_results(master: tk.Misc, report: str) -> None:
    window = tk.Toplevel(master)
    window.title("Eksperimentu rezultāti")
    window.geometry("720x520")

    frame = ttk.Frame(window, padding=16)
    frame.pack(fill="both", expand=True)

    text = tk.Text(frame, wrap="word", font=("Consolas", 10))
    text.insert("1.0", report)
    text.configure(state="disabled")
    text.pack(fill="both", expand=True)

    ttk.Button(frame, text="Aizvērt", command=window.destroy).pack(anchor="e", pady=(12, 0))
