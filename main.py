"""One-line 2027 chaos forecast.

Champion of a 12-candidate pairwise tournament judged by the bounty brief
(see TOURNAMENT.md): a week's pay buys three days of groceries (prices), a
landlord texting 'rent in dollars now' (currency/credit), a job-centre queue
at 4 a.m. (jobs) — one scene, one hard ratio, one quotable voice, 134 chars.
Deterministic, standard library only, no network, no randomness.
"""
import os
from pathlib import Path


FORECAST = (
    "In 2027 a week's pay buys three days of groceries, "
    "the landlord texts 'rent in dollars now', "
    "and the job centre queue starts at 4 a.m."
)

def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(FORECAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
