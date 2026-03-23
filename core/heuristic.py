"""Heuristic evaluation used at the search depth limit."""

from __future__ import annotations

from core.game_state import GameState
from core.move_generator import get_legal_moves
from models.enums import Player


def evaluate_state(state: GameState) -> float:
    """Simple, explainable heuristic from the computer perspective."""

    legal_moves = get_legal_moves(state)
    score_term = 4.0 * state.score_difference()

    mobility_term = 0.35 * len(legal_moves)
    if state.current_player is Player.HUMAN:
        mobility_term *= -1

    immediate_potential = 0.0
    for move in legal_moves:
        result = state.current_number // move
        if result % 2 == 0:
            immediate_potential += 0.8
        else:
            immediate_potential += 1.0

    if state.current_player is Player.HUMAN:
        immediate_potential *= -1

    lead_sign = 0
    if state.score_difference() > 0:
        lead_sign = 1
    elif state.score_difference() < 0:
        lead_sign = -1

    endgame_term = lead_sign * (40.0 / max(state.current_number, 10))

    return score_term + mobility_term + immediate_potential + endgame_term
