"""Rules engine for applying legal moves."""

from __future__ import annotations

from dataclasses import dataclass

from core.game_state import GameState
from core.move_generator import get_legal_moves
from models.enums import Player


@dataclass(slots=True)
class AppliedMove:
    acting_player: Player
    divisor: int
    previous_number: int
    result_number: int
    human_score_delta: int
    computer_score_delta: int
    description: str
    next_state: GameState


class RulesEngine:
    """Applies the game rules to a state and produces the next state."""

    @staticmethod
    def apply_move(state: GameState, divisor: int) -> AppliedMove:
        legal_moves = get_legal_moves(state)
        if divisor not in legal_moves:
            raise ValueError(f"Nelegals gajiens: dalit ar {divisor}.")

        result_number = state.current_number // divisor
        human_score = state.human_score
        computer_score = state.computer_score
        human_delta = 0
        computer_delta = 0

        if result_number % 2 == 0:
            if state.current_player is Player.HUMAN:
                computer_delta = -1
                computer_score -= 1
                score_text = "dators zaude 1 punktu"
            else:
                human_delta = -1
                human_score -= 1
                score_text = "cilveks zaude 1 punktu"
        else:
            if state.current_player is Player.HUMAN:
                human_delta = 1
                human_score += 1
                score_text = "cilveks iegust 1 punktu"
            else:
                computer_delta = 1
                computer_score += 1
                score_text = "dators iegust 1 punktu"

        description = (
            f"{state.current_player.value} dala {state.current_number} ar {divisor}, "
            f"iegust {result_number}; {score_text}. "
            f"Punkti -> cilveks: {human_score}, dators: {computer_score}. "
            f"Nakamais gajiens: {state.current_player.opponent().value}."
        )
        next_state = state.create_next_state(
            next_number=result_number,
            human_score=human_score,
            computer_score=computer_score,
            next_player=state.current_player.opponent(),
            move_description=description,
        )
        return AppliedMove(
            acting_player=state.current_player,
            divisor=divisor,
            previous_number=state.current_number,
            result_number=result_number,
            human_score_delta=human_delta,
            computer_score_delta=computer_delta,
            description=description,
            next_state=next_state,
        )
