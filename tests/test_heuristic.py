from core.game_state import GameState
from core.heuristic import evaluate_state
from models.enums import Player


def test_heuristic_prefers_better_computer_score() -> None:
    better_state = GameState(
        current_number=60,
        human_score=0,
        computer_score=2,
        current_player=Player.COMPUTER,
    )
    worse_state = GameState(
        current_number=60,
        human_score=2,
        computer_score=0,
        current_player=Player.COMPUTER,
    )

    assert evaluate_state(better_state) > evaluate_state(worse_state)


def test_heuristic_penalizes_human_turn_with_many_options() -> None:
    human_turn = GameState(current_number=24, current_player=Player.HUMAN)
    computer_turn = GameState(current_number=24, current_player=Player.COMPUTER)

    assert evaluate_state(computer_turn) > evaluate_state(human_turn)
