"""Shared search result structures."""

from __future__ import annotations

from dataclasses import dataclass

from core.game_state import GameState
from core.game_tree import GameTreeNode
from core.heuristic import evaluate_state
from models.enums import Player


@dataclass(slots=True)
class SearchStats:
    generated_nodes: int = 0
    evaluated_nodes: int = 0
    execution_time: float = 0.0


@dataclass(slots=True)
class SearchResult:
    selected_move: int | None
    score: float
    stats: SearchStats
    root: GameTreeNode


def score_state_for_computer(state: GameState) -> float:
    """Returns a terminal utility or heuristic value from the computer perspective."""

    if state.is_terminal():
        winner = state.get_winner()
        if winner is Player.COMPUTER:
            return 1000.0 + state.score_difference()
        if winner is Player.HUMAN:
            return -1000.0 + state.score_difference()
        return float(state.score_difference())
    return evaluate_state(state)
