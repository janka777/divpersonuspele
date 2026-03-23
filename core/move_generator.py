"""Legal move generation."""

from __future__ import annotations

from core.game_state import GameState

VALID_DIVISORS: tuple[int, int, int] = (2, 3, 4)


def get_legal_moves(state: GameState) -> list[int]:
    return [divisor for divisor in VALID_DIVISORS if state.current_number % divisor == 0]
