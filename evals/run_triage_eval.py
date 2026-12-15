"""Comparación real de triage; no utiliza las expectativas como predicción."""
import argparse
from evals.common import run_comparison


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-judge", action="store_true")
    args = parser.parse_args()
    run_comparison("triage", skip_judge=args.skip_judge)


if __name__ == "__main__":
    main()
