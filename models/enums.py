"""Domain enumerations."""

from __future__ import annotations

from enum import Enum


class Player(str, Enum):
    HUMAN = "Cilveks"
    COMPUTER = "Dators"

    def opponent(self) -> "Player":
        return Player.COMPUTER if self is Player.HUMAN else Player.HUMAN


class AlgorithmType(str, Enum):
    MINIMAX = "Minimax"
    ALPHABETA = "Alpha-Beta"
