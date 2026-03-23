"""Start screen for selecting game settings."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from models.enums import AlgorithmType, Player


class StartScreen(ttk.Frame):
    def __init__(
        self,
        master: tk.Misc,
        *,
        start_numbers: list[int],
        on_refresh_numbers,
        on_start_game,
        on_run_experiments,
    ) -> None:
        super().__init__(master, padding=20)
        self.on_refresh_numbers = on_refresh_numbers
        self.on_start_game = on_start_game
        self.on_run_experiments = on_run_experiments

        self.selected_number = tk.IntVar(value=start_numbers[0])
        self.selected_starter = tk.StringVar(value=Player.HUMAN.value)
        self.selected_algorithm = tk.StringVar(value=AlgorithmType.MINIMAX.value)
        self.depth_value = tk.IntVar(value=4)

        self.columnconfigure(0, weight=1)
        self._number_buttons: list[ttk.Radiobutton] = []

        ttk.Label(
            self,
            text="Deterministiska dalisanas spele",
            font=("Segoe UI", 18, "bold"),
        ).grid(row=0, column=0, sticky="w")

        ttk.Label(
            self,
            text="Izvelies sakuma skaitli, pirmo speletaju un algoritmu.",
        ).grid(row=1, column=0, sticky="w", pady=(5, 15))

        numbers_frame = ttk.LabelFrame(self, text="Sakuma skaitli", padding=12)
        numbers_frame.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        numbers_frame.columnconfigure(0, weight=1)
        self.numbers_container = ttk.Frame(numbers_frame)
        self.numbers_container.grid(row=0, column=0, sticky="w")
        self._build_number_buttons(start_numbers)

        ttk.Button(
            numbers_frame,
            text="Generet jaunus skaitlus",
            command=self._refresh_numbers,
        ).grid(row=1, column=0, sticky="w", pady=(10, 0))

        starter_frame = ttk.LabelFrame(self, text="Kurs sak?", padding=12)
        starter_frame.grid(row=3, column=0, sticky="ew", pady=(0, 12))
        for index, player in enumerate(Player):
            ttk.Radiobutton(
                starter_frame,
                text=player.value,
                value=player.value,
                variable=self.selected_starter,
            ).grid(row=0, column=index, sticky="w", padx=(0, 12))

        algorithm_frame = ttk.LabelFrame(self, text="Algoritms", padding=12)
        algorithm_frame.grid(row=4, column=0, sticky="ew", pady=(0, 12))
        for index, algorithm in enumerate(AlgorithmType):
            ttk.Radiobutton(
                algorithm_frame,
                text=algorithm.value,
                value=algorithm.value,
                variable=self.selected_algorithm,
            ).grid(row=0, column=index, sticky="w", padx=(0, 12))

        depth_frame = ttk.Frame(self)
        depth_frame.grid(row=5, column=0, sticky="w", pady=(0, 18))
        ttk.Label(depth_frame, text="Meklesanas dzilums:").grid(row=0, column=0, padx=(0, 8))
        ttk.Spinbox(
            depth_frame,
            from_=1,
            to=8,
            width=5,
            textvariable=self.depth_value,
        ).grid(row=0, column=1)

        actions_frame = ttk.Frame(self)
        actions_frame.grid(row=6, column=0, sticky="ew")
        actions_frame.columnconfigure(0, weight=1)
        actions_frame.columnconfigure(1, weight=1)

        ttk.Button(
            actions_frame,
            text="Sakt speli",
            command=self._start_game,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 8))

        ttk.Button(
            actions_frame,
            text="Palaist 10 eksperimentus",
            command=self.on_run_experiments,
        ).grid(row=0, column=1, sticky="ew")

    def _build_number_buttons(self, start_numbers: list[int]) -> None:
        for button in self._number_buttons:
            button.destroy()
        self._number_buttons.clear()

        for index, number in enumerate(start_numbers):
            button = ttk.Radiobutton(
                self.numbers_container,
                text=str(number),
                value=number,
                variable=self.selected_number,
            )
            button.grid(row=index, column=0, sticky="w", pady=2)
            self._number_buttons.append(button)

        self.selected_number.set(start_numbers[0])

    def _refresh_numbers(self) -> None:
        numbers = self.on_refresh_numbers()
        self._build_number_buttons(numbers)

    def _start_game(self) -> None:
        starter = Player(self.selected_starter.get())
        algorithm = AlgorithmType(self.selected_algorithm.get())
        depth = self.depth_value.get()
        self.on_start_game(self.selected_number.get(), starter, algorithm, depth)
