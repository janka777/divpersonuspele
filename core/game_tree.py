"""Game tree node structures."""

from __future__ import annotations

from dataclasses import dataclass, field

from core.game_rules import RulesEngine
from core.game_state import GameState
from core.move_generator import get_legal_moves


@dataclass(slots=True)
class GameTreeNode:
    state: GameState
    parent: "GameTreeNode | None" = None
    children: list["GameTreeNode"] = field(default_factory=list)
    move_used: int | None = None
    heuristic_value: float | None = None

    def add_child(self, child: "GameTreeNode") -> None:
        self.children.append(child)


class GameTreeBuilder:
    """Expands a game tree node lazily up to the needed depth."""

    @staticmethod
    def expand_node(node: GameTreeNode) -> list[GameTreeNode]:
        if node.children:
            return node.children

        for move in get_legal_moves(node.state):
            applied_move = RulesEngine.apply_move(node.state, move)
            child = GameTreeNode(
                state=applied_move.next_state,
                parent=node,
                move_used=move,
            )
            node.add_child(child)
        return node.children
