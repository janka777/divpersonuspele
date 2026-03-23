"""Main in-game screen."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from models.enums import Player
from services.game_controller import GameSnapshot


class GameScreen(ttk.Frame):
    def __init__(self, master: tk.Misc, *, on_human_move, on_new_game, on_run_experiments) -> None:
        super().__init__(master, padding=20)
        self.on_human_move = on_human_move
        self.on_new_game = on_new_game
        self.on_run_experiments = on_run_experiments

        self.summary_var = tk.StringVar()
        self.last_move_var = tk.StringVar()
        self.computer_stats_var = tk.StringVar()
        self.algorithm_var = tk.StringVar()

        self.columnconfigure(0, weight=3)
        self.columnconfigure(1, weight=2)
        self.rowconfigure(3, weight=1)

        ttk.Label(self, text="Division Game", font=("Segoe UI", 18, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w"
        )

        ttk.Label(self, textvariable=self.algorithm_var, foreground="#3c4a63").grid(
            row=1, column=0, columnspan=2, sticky="w", pady=(4, 10)
        )

        summary_frame = ttk.LabelFrame(self, text="Pasreizejais stavoklis", padding=12)
        summary_frame.grid(row=2, column=0, sticky="nsew", padx=(0, 12), pady=(0, 12))
        ttk.Label(
            summary_frame,
            textvariable=self.summary_var,
            font=("Consolas", 13),
            justify="left",
        ).pack(anchor="w")

        move_frame = ttk.LabelFrame(self, text="Gajieni", padding=12)
        move_frame.grid(row=2, column=1, sticky="nsew", pady=(0, 12))
        for column in range(3):
            move_frame.columnconfigure(column, weight=1)
        self.move_buttons: dict[int, ttk.Button] = {}
        for index, divisor in enumerate((2, 3, 4)):
            button = ttk.Button(
                move_frame,
                text=f"Dalit ar {divisor}",
                command=lambda current=divisor: self.on_human_move(current),
            )
            button.grid(row=0, column=index, sticky="ew", padx=4, pady=4)
            self.move_buttons[divisor] = button

        status_frame = ttk.LabelFrame(self, text="Pedejais gajiens", padding=12)
        status_frame.grid(row=3, column=0, sticky="nsew", padx=(0, 12), pady=(0, 12))
        ttk.Label(status_frame, textvariable=self.last_move_var, wraplength=620, justify="left").grid(
            row=0, column=0, sticky="w"
        )

        stats_frame = ttk.LabelFrame(self, text="Datora pedeja gajiena statistika", padding=12)
        stats_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        ttk.Label(stats_frame, textvariable=self.computer_stats_var, justify="left").grid(
            row=0, column=0, sticky="w"
        )

        history_frame = ttk.LabelFrame(self, text="Soju vesture", padding=12)
        history_frame.grid(row=3, column=1, sticky="nsew", pady=(0, 12))
        history_frame.rowconfigure(0, weight=1)
        history_frame.columnconfigure(0, weight=1)

        self.history_list = tk.Listbox(history_frame, font=("Consolas", 10))
        self.history_list.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(history_frame, orient="vertical", command=self.history_list.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.history_list.configure(yscrollcommand=scrollbar.set)

        actions_frame = ttk.Frame(self)
        actions_frame.grid(row=5, column=0, columnspan=2, sticky="ew")
        actions_frame.columnconfigure(0, weight=1)
        actions_frame.columnconfigure(1, weight=1)

        ttk.Button(actions_frame, text="Jauna spele", command=self.on_new_game).grid(
            row=0, column=0, sticky="ew", padx=(0, 8)
        )
        ttk.Button(
            actions_frame,
            text="Palaist 10 eksperimentus",
            command=self.on_run_experiments,
        ).grid(row=0, column=1, sticky="ew")

    def set_snapshot(self, snapshot: GameSnapshot) -> None:
        self.summary_var.set(
            "\n".join(
                [
                    f"Number: {snapshot.current_number}",
                    f"Human:  {snapshot.human_score}",
                    f"AI:     {snapshot.computer_score}",
                    f"Turn:   {snapshot.current_player.value}",
                    f"Moves:  {', '.join(str(move) for move in snapshot.legal_moves) or 'nav'}",
                ]
            )
        )
        self.algorithm_var.set(
            f"Algoritms: {snapshot.algorithm.value} | Meklesanas dzilums: {snapshot.search_depth}"
        )
        self.last_move_var.set(snapshot.last_move_text)
        self._refresh_history(snapshot.history_lines)

        if snapshot.last_computer_summary is None:
            self.computer_stats_var.set("Dators vel nav veicis gajienu.")
        else:
            summary = snapshot.last_computer_summary
            self.computer_stats_var.set(
                "\n".join(
                    [
                        f"Izveletais gajiens: dalit ar {summary.selected_move}",
                        f"Generetas virsotnes: {summary.generated_nodes}",
                        f"Novertetas virsotnes: {summary.evaluated_nodes}",
                        f"Izpildes laiks: {summary.execution_time:.6f} s",
                        f"Algoritma vertejums: {summary.expected_score:.2f}",
                    ]
                )
            )

        for divisor, button in self.move_buttons.items():
            if snapshot.is_terminal or snapshot.current_player is not Player.HUMAN:
                button.state(["disabled"])
            elif divisor in snapshot.legal_moves:
                button.state(["!disabled"])
            else:
                button.state(["disabled"])

    def _refresh_history(self, history_lines: list[str]) -> None:
        self.history_list.delete(0, tk.END)
        for index, line in enumerate(history_lines, start=1):
            self.history_list.insert(tk.END, f"{index}. {line}")
        if history_lines:
            self.history_list.see(tk.END)
