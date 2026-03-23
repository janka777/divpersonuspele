"""Controller that coordinates the UI and the domain logic."""

from __future__ import annotations

from dataclasses import dataclass

from algorithms.alphabeta import AlphaBetaSearch
from algorithms.minimax import MinimaxSearch
from algorithms.search_stats import SearchResult
from core.game_rules import RulesEngine
from core.game_state import GameState
from core.move_generator import get_legal_moves
from models.enums import AlgorithmType, Player
from services.random_start_numbers import generate_start_numbers


@dataclass(slots=True)
class ComputerMoveSummary:
    selected_move: int
    generated_nodes: int
    evaluated_nodes: int
    execution_time: float
    expected_score: float


@dataclass(slots=True)
class GameSnapshot:
    current_number: int
    human_score: int
    computer_score: int
    current_player: Player
    legal_moves: list[int]
    last_move_text: str
    is_terminal: bool
    winner: Player | None
    is_draw: bool
    algorithm: AlgorithmType
    search_depth: int
    last_computer_summary: ComputerMoveSummary | None
    history_lines: list[str]


class GameController:
    def __init__(self) -> None:
        self.algorithm = AlgorithmType.MINIMAX
        self.search_depth = 4
        self.state: GameState | None = None
        self.start_numbers = generate_start_numbers()
        self.starting_number: int | None = None
        self.starting_player: Player = Player.HUMAN
        self.last_computer_summary: ComputerMoveSummary | None = None

    def refresh_start_numbers(self) -> list[int]:
        self.start_numbers = generate_start_numbers()
        return self.start_numbers

    def start_new_game(
        self,
        *,
        selected_number: int,
        starter: Player,
        algorithm: AlgorithmType,
        search_depth: int,
    ) -> GameSnapshot:
        if search_depth < 1:
            raise ValueError("Meklesanas dzilumam jabut vismaz 1.")
        if selected_number not in self.start_numbers:
            raise ValueError("Izveletais sakuma skaitlis vairs nav pieejams.")

        self.algorithm = algorithm
        self.search_depth = search_depth
        self.starting_number = selected_number
        self.starting_player = starter
        self.last_computer_summary = None
        self.state = GameState(
            current_number=selected_number,
            human_score=0,
            computer_score=0,
            current_player=starter,
            move_history=[],
            depth=0,
        )
        return self.get_snapshot(last_move_text="Spele sakta.")

    def get_snapshot(self, last_move_text: str | None = None) -> GameSnapshot:
        if self.state is None:
            raise RuntimeError("Spele vel nav inicializeta.")

        winner = self.state.get_winner()
        last_text = last_move_text or (
            self.state.move_history[-1] if self.state.move_history else "Nav veikts neviens gajiens."
        )
        return GameSnapshot(
            current_number=self.state.current_number,
            human_score=self.state.human_score,
            computer_score=self.state.computer_score,
            current_player=self.state.current_player,
            legal_moves=get_legal_moves(self.state),
            last_move_text=last_text,
            is_terminal=self.state.is_terminal(),
            winner=winner,
            is_draw=self.state.is_terminal() and winner is None,
            algorithm=self.algorithm,
            search_depth=self.search_depth,
            last_computer_summary=self.last_computer_summary,
            history_lines=self._build_history_lines(),
        )

    def apply_human_move(self, divisor: int) -> GameSnapshot:
        if self.state is None:
            raise RuntimeError("Spele vel nav inicializeta.")
        if self.state.current_player is not Player.HUMAN:
            raise ValueError("Paslaik nav cilveka gajiens.")

        applied_move = RulesEngine.apply_move(self.state, divisor)
        self.state = applied_move.next_state
        return self.get_snapshot(last_move_text=applied_move.description)

    def perform_computer_turn(self) -> GameSnapshot:
        if self.state is None:
            raise RuntimeError("Spele vel nav inicializeta.")
        if self.state.current_player is not Player.COMPUTER:
            raise ValueError("Paslaik nav datora gajiens.")

        result = self._search().choose_move(self.state)
        if result.selected_move is None:
            return self.get_snapshot(last_move_text="Dators nevar veikt legalu gajienu.")

        applied_move = RulesEngine.apply_move(self.state, result.selected_move)
        self.state = applied_move.next_state
        self.last_computer_summary = self._build_summary(result)
        return self.get_snapshot(last_move_text=applied_move.description)

    def _search(self) -> MinimaxSearch | AlphaBetaSearch:
        if self.algorithm is AlgorithmType.ALPHABETA:
            return AlphaBetaSearch(self.search_depth)
        return MinimaxSearch(self.search_depth)

    @staticmethod
    def _build_summary(result: SearchResult) -> ComputerMoveSummary:
        if result.selected_move is None:
            raise ValueError("Nav iespejams uzbuvet kopsavilkumu bez izveleta gajiena.")
        return ComputerMoveSummary(
            selected_move=result.selected_move,
            generated_nodes=result.stats.generated_nodes,
            evaluated_nodes=result.stats.evaluated_nodes,
            execution_time=result.stats.execution_time,
            expected_score=result.score,
        )

    def _build_history_lines(self) -> list[str]:
        if self.state is None:
            return []

        start_number = self.starting_number if self.starting_number is not None else self.state.current_number
        initial_line = (
            f"Starts -> skaitlis: {start_number}, cilveks: 0, dators: 0. "
            f"Pirmais gajiens: {self.starting_player.value}."
        )
        return [initial_line, *self.state.move_history]
