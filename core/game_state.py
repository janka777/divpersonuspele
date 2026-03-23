"""Game state model."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from models.enums import Player


@dataclass(slots=True)
class GameState:
    """Represents one position in the game tree."""

    current_number: int
    human_score: int = 0
    computer_score: int = 0
    current_player: Player = Player.HUMAN
    move_history: list[str] = field(default_factory=list)
    depth: int = 0

    def is_terminal(self) -> bool:
        from core.move_generator import get_legal_moves

        return self.current_number <= 10 or not get_legal_moves(self)

    def get_winner(self) -> Player | None:
        if not self.is_terminal():
            return None
        if self.human_score > self.computer_score:
            return Player.HUMAN
        if self.computer_score > self.human_score:
            return Player.COMPUTER
        return None

    def clone_with_updates(self, **changes: Any) -> "GameState":
        data = {
            "current_number": self.current_number,
            "human_score": self.human_score,
            "computer_score": self.computer_score,
            "current_player": self.current_player,
            "move_history": list(self.move_history),
            "depth": self.depth,
        }
        data.update(changes)
        return GameState(**data)

    def create_next_state(
        self,
        *,
        next_number: int,
        human_score: int,
        computer_score: int,
        next_player: Player,
        move_description: str,
    ) -> "GameState":
        history = list(self.move_history)
        history.append(move_description)
        return GameState(
            current_number=next_number,
            human_score=human_score,
            computer_score=computer_score,
            current_player=next_player,
            move_history=history,
            depth=self.depth + 1,
        )

    def score_difference(self) -> int:
        """Positive values are good for the computer."""

        return self.computer_score - self.human_score
