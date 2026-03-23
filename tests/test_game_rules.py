from core.game_rules import RulesEngine
from core.game_state import GameState
from models.enums import Player


def test_even_result_subtracts_point_from_opponent() -> None:
    state = GameState(current_number=24, current_player=Player.HUMAN)
    applied = RulesEngine.apply_move(state, 3)

    assert applied.result_number == 8
    assert applied.next_state.human_score == 0
    assert applied.next_state.computer_score == -1
    assert applied.next_state.current_player is Player.COMPUTER


def test_terminal_state_is_detected_when_number_small_enough() -> None:
    state = GameState(current_number=10, current_player=Player.HUMAN)

    assert state.is_terminal() is True
