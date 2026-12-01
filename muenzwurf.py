#!/usr/bin/env python3
"""Münzwurf-Simulator: Kopf oder Zahl, Serien und Wartezeiten verstehen.

Simuliert faire Münzwürfe und zeigt:
- Anteil Kopf/Zahl bei vielen Würfen (Gesetz der großen Zahlen)
- längste Serie (Streak) in einer Wurfreihe
- durchschnittliche Wartezeit auf HH vs. HT (überraschend verschieden!)

Beispiele:
    python3 muenzwurf.py --flips 1000
    python3 muenzwurf.py --flips 10000 --seed 42
    python3 muenzwurf.py --waiting 2000
"""

import argparse
import random
from collections import Counter


def flip_series(n: int, rng: random.Random) -> list[str]:
    """Wirft n-mal eine faire Münze. 'K' = Kopf, 'Z' = Zahl."""
    return [rng.choice("KZ") for _ in range(n)]


def longest_streak(series: list[str]) -> tuple[str, int]:
    """Findet die längste Serie gleicher Ergebnisse."""
    best_char, best_len = series[0], 1
    cur_char, cur_len = series[0], 1
    for ch in series[1:]:
        if ch == cur_char:
            cur_len += 1
        else:
            cur_char, cur_len = ch, 1
        if cur_len > best_len:
            best_char, best_len = cur_char, cur_len
    return best_char, best_len


def report(n: int, rng: random.Random) -> None:
    series = flip_series(n, rng)
    counts = Counter(series)
    heads = counts.get("K", 0)
    tails = counts.get("Z", 0)
    char, length = longest_streak(series)
    print(f"Würfe: {n}")
    print(f"Kopf:  {heads} ({heads / n:.1%})")
    print(f"Zahl:  {tails} ({tails / n:.1%})")
    print(f"Längste Serie: {length}x {char}")
    print("Erwartung bei fairer Münze: je 50 % — Abweichungen sind normal,")
    print("sie werden relativ kleiner, je mehr Würfe du simulierst.")


def waiting_time(pattern: str, rng: random.Random) -> int:
    """Würfe, bis das Muster (z. B. 'KK' oder 'KZ') zum ersten Mal fällt."""
    window = ""
    flips = 0
    while not window.endswith(pattern):
        window += rng.choice("KZ")
        flips += 1
    return flips


def report_waiting(trials: int, rng: random.Random) -> None:
    for pattern in ("KK", "KZ"):
        times = [waiting_time(pattern, rng) for _ in range(trials)]
        avg = sum(times) / len(times)
        print(f"Muster {pattern}: durchschnittliche Wartezeit {avg:.2f} Würfe "
              f"(über {trials} Versuche)")
    print("Überraschung: KK braucht im Schnitt 6 Würfe, KZ nur 4 —")
    print("obwohl beide Muster bei zwei Würfen gleich wahrscheinlich sind.")
    print("Der Grund: Bei KK kostet ein Fehlschlag mehr Fortschritt als bei KZ.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Münzwurf-Simulator (Kopf oder Zahl)")
    parser.add_argument("--flips", type=int, default=1000,
                        help="Anzahl der Würfe für die Statistik (Standard: 1000)")
    parser.add_argument("--waiting", type=int, default=0,
                        help="Versuche für den Wartezeit-Vergleich KK vs. KZ (0 = aus)")
    parser.add_argument("--seed", type=int, default=None,
                        help="Zufalls-Seed für reproduzierbare Ergebnisse")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    if args.waiting > 0:
        report_waiting(args.waiting, rng)
    else:
        report(args.flips, rng)


if __name__ == "__main__":
    main()
