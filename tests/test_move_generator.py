from core.game_state import GameState
from core.move_generator import get_legal_moves


def test_all_moves_are_generated_for_number_divisible_by_2_3_4() -> None:
    state = GameState(current_number=24)

    assert get_legal_moves(state) == [2, 3, 4]


def test_only_valid_divisions_are_returned() -> None:
    state = GameState(current_number=18)

    assert get_legal_moves(state) == [2, 3]
