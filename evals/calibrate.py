"""Importa veredictos humanos explícitos; nunca los genera."""
import argparse
import json
from pathlib import Path


def calibration_metrics(records):
    if len(records) != 10 or len({r["case_id"] for r in records}) != 10:
        raise ValueError("Se requieren diez casos distintos")
    if any(r.get("human_verdict") not in ("yes", "no") or r.get("judge_verdict") not in ("yes", "no") for r in records):
        raise ValueError("Faltan veredictos humanos o del juez: no se calcula una matriz parcial ficticia")
    counts = dict(TP=0, TN=0, FP=0, FN=0)
    for r in records:
        h, j = r["human_verdict"], r["judge_verdict"]
        counts[{("yes", "yes"): "TP", ("no", "no"): "TN", ("no", "yes"): "FP", ("yes", "no"): "FN"}[(h, j)]] += 1
    agreement = (counts["TP"] + counts["TN"]) / 10
    h_yes = sum(r["human_verdict"] == "yes" for r in records) / 10
    j_yes = sum(r["judge_verdict"] == "yes" for r in records) / 10
    chance = h_yes*j_yes + (1-h_yes)*(1-j_yes)
    return {**counts, "agreement": agreement, "cohen_kappa": (agreement-chance)/(1-chance) if chance < 1 else None}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    args = p.parse_args()
    print(json.dumps(calibration_metrics(json.loads(args.file.read_text(encoding="utf-8"))), indent=2))


if __name__ == "__main__":
    main()
