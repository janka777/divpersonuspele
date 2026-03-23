"""Runs automated experiments with a simulated human player."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import random
from statistics import mean

from algorithms.alphabeta import AlphaBetaSearch
from algorithms.minimax import MinimaxSearch
from core.game_rules import RulesEngine
from core.game_state import GameState
from core.move_generator import get_legal_moves
from models.enums import AlgorithmType, Player
from services.random_start_numbers import generate_start_numbers

PROJECT_ROOT = Path(__file__).resolve().parent.parent
EXPERIMENT_NOTES_PATH = PROJECT_ROOT / "docs" / "experiment_notes.md"


@dataclass(slots=True)
class ExperimentSummary:
    algorithm: AlgorithmType
    total_games: int
    computer_wins: int
    human_wins: int
    draws: int
    average_generated_nodes: float
    average_evaluated_nodes: float
    average_move_time: float


def simulated_human_move(state: GameState, rng: random.Random) -> int:
    """Greedy simulated human: maximize immediate score swing, then reduce the number."""

    legal_moves = get_legal_moves(state)
    if not legal_moves:
        raise ValueError("Simuletajam cilvekam nav legalu gajienu.")

    best_move = legal_moves[0]
    best_key = (-10_000.0, -10_000.0, -10_000.0)
    for move in legal_moves:
        applied = RulesEngine.apply_move(state, move)
        score_swing = applied.next_state.human_score - applied.next_state.computer_score
        candidate_key = (score_swing, -applied.result_number, rng.random())
        if candidate_key > best_key:
            best_key = candidate_key
            best_move = move
    return best_move


def _build_search(algorithm: AlgorithmType, depth_limit: int) -> MinimaxSearch | AlphaBetaSearch:
    if algorithm is AlgorithmType.ALPHABETA:
        return AlphaBetaSearch(depth_limit)
    return MinimaxSearch(depth_limit)


def run_experiments(
    games_per_algorithm: int = 10,
    depth_limit: int = 4,
    seed: int = 42,
) -> list[ExperimentSummary]:
    rng = random.Random(seed)
    summaries: list[ExperimentSummary] = []

    for algorithm in (AlgorithmType.MINIMAX, AlgorithmType.ALPHABETA):
        computer_wins = 0
        human_wins = 0
        draws = 0
        generated_nodes_per_move: list[int] = []
        evaluated_nodes_per_move: list[int] = []
        move_times: list[float] = []

        for game_index in range(games_per_algorithm):
            algorithm_offset = 100 if algorithm is AlgorithmType.ALPHABETA else 0
            start_numbers = generate_start_numbers(seed=seed + game_index + algorithm_offset)
            selected_number = rng.choice(start_numbers)
            starter = Player.HUMAN if game_index % 2 == 0 else Player.COMPUTER
            state = GameState(current_number=selected_number, current_player=starter)

            while not state.is_terminal():
                if state.current_player is Player.HUMAN:
                    move = simulated_human_move(state, rng)
                    state = RulesEngine.apply_move(state, move).next_state
                else:
                    search = _build_search(algorithm, depth_limit)
                    result = search.choose_move(state)
                    if result.selected_move is None:
                        break
                    generated_nodes_per_move.append(result.stats.generated_nodes)
                    evaluated_nodes_per_move.append(result.stats.evaluated_nodes)
                    move_times.append(result.stats.execution_time)
                    state = RulesEngine.apply_move(state, result.selected_move).next_state

            winner = state.get_winner()
            if winner is Player.COMPUTER:
                computer_wins += 1
            elif winner is Player.HUMAN:
                human_wins += 1
            else:
                draws += 1

        summaries.append(
            ExperimentSummary(
                algorithm=algorithm,
                total_games=games_per_algorithm,
                computer_wins=computer_wins,
                human_wins=human_wins,
                draws=draws,
                average_generated_nodes=mean(generated_nodes_per_move) if generated_nodes_per_move else 0.0,
                average_evaluated_nodes=mean(evaluated_nodes_per_move) if evaluated_nodes_per_move else 0.0,
                average_move_time=mean(move_times) if move_times else 0.0,
            )
        )

    return summaries


def format_experiment_report(
    summaries: list[ExperimentSummary],
    depth_limit: int,
    seed: int,
) -> str:
    lines = [
        "# Eksperimentu piezimes",
        "",
        "Sie rezultati ir ieguti ar simuletu cilveka pretinieku, nevis ar manualu ievadi.",
        "Simuletais cilveks izmanto vienkarsu greedy strategiju: izvelas gajienu ar labako tulitejo punktu starpibas uzlabojumu no cilveka perspektivas.",
        "",
        f"- Spelu skaits katram algoritmam: {summaries[0].total_games if summaries else 0}",
        f"- Meklesanas dzilums: {depth_limit}",
        f"- Nejauzibas sekla: {seed}",
        "",
    ]

    for summary in summaries:
        lines.extend(
            [
                f"## {summary.algorithm.value}",
                "",
                f"- total_games: {summary.total_games}",
                f"- computer_wins: {summary.computer_wins}",
                f"- human_wins: {summary.human_wins}",
                f"- draws: {summary.draws}",
                f"- average_generated_nodes: {summary.average_generated_nodes:.2f}",
                f"- average_evaluated_nodes: {summary.average_evaluated_nodes:.2f}",
                f"- average_move_time: {summary.average_move_time:.6f} s",
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def run_and_save_experiments(
    games_per_algorithm: int = 10,
    depth_limit: int = 4,
    seed: int = 42,
) -> list[ExperimentSummary]:
    summaries = run_experiments(
        games_per_algorithm=games_per_algorithm,
        depth_limit=depth_limit,
        seed=seed,
    )
    report = format_experiment_report(summaries, depth_limit=depth_limit, seed=seed)
    EXPERIMENT_NOTES_PATH.write_text(report, encoding="utf-8")
    print(report)
    return summaries
