"""Minimax with alpha-beta pruning."""

from __future__ import annotations

import time

from algorithms.search_stats import SearchResult, SearchStats, score_state_for_computer
from core.game_state import GameState
from core.game_tree import GameTreeBuilder, GameTreeNode
from models.enums import Player


class AlphaBetaSearch:
    def __init__(self, depth_limit: int) -> None:
        self.depth_limit = depth_limit

    def choose_move(self, state: GameState) -> SearchResult:
        root = GameTreeNode(state=state)
        stats = SearchStats(generated_nodes=1)
        start_time = time.perf_counter()
        score, move = self._alphabeta(
            node=root,
            remaining_depth=self.depth_limit,
            alpha=float("-inf"),
            beta=float("inf"),
            stats=stats,
        )
        stats.execution_time = time.perf_counter() - start_time
        return SearchResult(selected_move=move, score=score, stats=stats, root=root)

    def _alphabeta(
        self,
        node: GameTreeNode,
        remaining_depth: int,
        alpha: float,
        beta: float,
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
                child_score, _ = self._alphabeta(
                    child,
                    remaining_depth - 1,
                    alpha,
                    beta,
                    stats,
                )
                if child_score > best_score:
                    best_score = child_score
                    best_move = child.move_used
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
            node.heuristic_value = best_score
            return best_score, best_move

        best_score = float("inf")
        best_move = None
        for child in children:
            child_score, _ = self._alphabeta(
                child,
                remaining_depth - 1,
                alpha,
                beta,
                stats,
            )
            if child_score < best_score:
                best_score = child_score
                best_move = child.move_used
            beta = min(beta, best_score)
            if beta <= alpha:
                break
        node.heuristic_value = best_score
        return best_score, best_move
