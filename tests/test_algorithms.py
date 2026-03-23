from algorithms.alphabeta import AlphaBetaSearch
from algorithms.minimax import MinimaxSearch
from core.game_state import GameState
from core.move_generator import get_legal_moves
from models.enums import Player


def test_minimax_returns_legal_move() -> None:
    state = GameState(current_number=48, current_player=Player.COMPUTER)
    result = MinimaxSearch(depth_limit=4).choose_move(state)

    assert result.selected_move in get_legal_moves(state)


def test_alphabeta_returns_legal_move() -> None:
    state = GameState(current_number=48, current_player=Player.COMPUTER)
    result = AlphaBetaSearch(depth_limit=4).choose_move(state)

    assert result.selected_move in get_legal_moves(state)


def test_alphabeta_evaluates_no_more_nodes_than_minimax() -> None:
    state = GameState(current_number=288, current_player=Player.COMPUTER)
    minimax_result = MinimaxSearch(depth_limit=5).choose_move(state)
    alphabeta_result = AlphaBetaSearch(depth_limit=5).choose_move(state)

    assert alphabeta_result.stats.evaluated_nodes <= minimax_result.stats.evaluated_nodes
