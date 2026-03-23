"""Top-level tkinter application."""

from __future__ import annotations

import tkinter as tk

from models.enums import AlgorithmType, Player
from services.experiment_runner import format_experiment_report, run_and_save_experiments
from services.game_controller import GameController, GameSnapshot
from ui import dialogs
from ui.game_screen import GameScreen
from ui.start_screen import StartScreen


class GameApplication:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Deterministiska dalisanas spele")
        self.root.geometry("760x560")
        self.root.minsize(720, 520)

        self.controller = GameController()
        self.current_frame: tk.Widget | None = None
        self.game_screen: GameScreen | None = None
        self.game_over_shown = False
        self.pending_after_id: str | None = None

        self.show_start_screen()

    def run(self) -> None:
        self.root.mainloop()

    def show_start_screen(self) -> None:
        self._cancel_pending_computer_turn()
        self.game_over_shown = False
        self.controller.refresh_start_numbers()
        start_screen = StartScreen(
            self.root,
            start_numbers=self.controller.start_numbers,
            on_refresh_numbers=self.controller.refresh_start_numbers,
            on_start_game=self.start_game,
            on_run_experiments=self.run_experiments_from_ui,
        )
        self._set_frame(start_screen)

    def start_game(
        self,
        selected_number: int,
        starter: Player,
        algorithm: AlgorithmType,
        depth: int,
    ) -> None:
        self._cancel_pending_computer_turn()
        try:
            snapshot = self.controller.start_new_game(
                selected_number=selected_number,
                starter=starter,
                algorithm=algorithm,
                search_depth=depth,
            )
        except ValueError as exc:
            dialogs.show_error(str(exc))
            return

        self.game_screen = GameScreen(
            self.root,
            on_human_move=self.handle_human_move,
            on_new_game=self.show_start_screen,
            on_run_experiments=self.run_experiments_from_ui,
        )
        self.game_screen.set_snapshot(snapshot)
        self._set_frame(self.game_screen)
        self._post_update(snapshot)

    def handle_human_move(self, divisor: int) -> None:
        try:
            snapshot = self.controller.apply_human_move(divisor)
        except ValueError as exc:
            dialogs.show_error(str(exc))
            return
        self._refresh_game_screen(snapshot)
        self._post_update(snapshot)

    def _perform_computer_move(self) -> None:
        self.pending_after_id = None
        try:
            snapshot = self.controller.perform_computer_turn()
        except ValueError as exc:
            dialogs.show_error(str(exc))
            return
        self._refresh_game_screen(snapshot)
        self._post_update(snapshot)

    def _post_update(self, snapshot: GameSnapshot) -> None:
        if snapshot.is_terminal:
            if not self.game_over_shown:
                dialogs.show_game_over(self._build_end_message(snapshot))
                self.game_over_shown = True
            return

        if snapshot.current_player is Player.COMPUTER:
            self.pending_after_id = self.root.after(150, self._perform_computer_move)

    def _refresh_game_screen(self, snapshot: GameSnapshot) -> None:
        if self.game_screen is not None:
            self.game_screen.set_snapshot(snapshot)

    def _set_frame(self, frame: tk.Widget) -> None:
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame
        self.current_frame.pack(fill="both", expand=True)

    def _cancel_pending_computer_turn(self) -> None:
        if self.pending_after_id is not None:
            self.root.after_cancel(self.pending_after_id)
            self.pending_after_id = None

    def run_experiments_from_ui(self) -> None:
        should_resume_ai = self.pending_after_id is not None
        self._cancel_pending_computer_turn()
        try:
            summaries = run_and_save_experiments()
            report = format_experiment_report(summaries, depth_limit=4, seed=42)
        except Exception as exc:  # pragma: no cover - GUI fallback
            dialogs.show_error(str(exc))
            return
        if should_resume_ai and self.controller.state is not None:
            self._post_update(self.controller.get_snapshot())
        dialogs.show_experiment_results(self.root, report)

    @staticmethod
    def _build_end_message(snapshot: GameSnapshot) -> str:
        if snapshot.is_draw:
            result_text = "Spele beidzas neizskirti."
        elif snapshot.winner is Player.HUMAN:
            result_text = "Uzvareja cilveks."
        else:
            result_text = "Uzvareja dators."
        return (
            f"{result_text}\n"
            f"Gala rezultats: cilveks {snapshot.human_score}, dators {snapshot.computer_score}."
        )
