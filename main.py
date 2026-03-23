"""Entry point for the study project game application."""

from __future__ import annotations

import argparse

from services.experiment_runner import run_and_save_experiments
from ui.main_window import GameApplication


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministiska divpersonu spele ar Minimax un Alpha-Beta."
    )
    parser.add_argument(
        "--experiments",
        action="store_true",
        help="Palaiz 10 eksperimentus ar katru algoritmu un saglaba rezultatus.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.experiments:
        run_and_save_experiments()
        return

    app = GameApplication()
    app.run()


if __name__ == "__main__":
    main()
