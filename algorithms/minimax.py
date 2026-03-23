"""Classic minimax search."""

from __future__ import annotations

import time

from algorithms.search_stats import SearchResult, SearchStats, score_state_for_computer
from core.game_state import GameState
from core.game_tree import GameTreeBuilder, GameTreeNode
from models.enums import Player


class MinimaxSearch:
    def __init__(self, depth_limit: int) -> None:
        self.depth_limit = depth_limit

    def choose_move(self, state: GameState) -> SearchResult:
        root = GameTreeNode(state=state)
        stats = SearchStats(generated_nodes=1)
        start_time = time.perf_counter()
        score, move = self._minimax(root, self.depth_limit, stats)
        stats.execution_time = time.perf_counter() - start_time
        return SearchResult(selected_move=move, score=score, stats=stats, root=root)

    def _minimax(
        self,
        node: GameTreeNode,
        remaining_depth: int,
        stats: SearchStats,
    ) -> tuple[float, int | None]:
        state = node.state
        if remaining_depth == 0 or state.is_terminal():
            score = score_state_for_computer(state)
            node.heuristic_value = score
            stats.evaluated_nodes += 1
            return score, None

        children = GameTreeBuilder.expand_node(node)
        stats.generated_nodes += len(children)

        if state.current_player is Player.COMPUTER:
            best_score = float("-inf")
            best_move = None
            for child in children:
                child_score, _ = self._minimax(child, remaining_depth - 1, stats)
                if child_score > best_score:
                    best_score = child_score
                    best_move = child.move_used
            node.heuristic_value = best_score
            return best_score, best_move

        best_score = float("inf")
        best_move = None
        for child in children:
            child_score, _ = self._minimax(child, remaining_depth - 1, stats)
            if child_score < best_score:
                best_score = child_score
                best_move = child.move_used
        node.heuristic_value = best_score
        return best_score, best_move
