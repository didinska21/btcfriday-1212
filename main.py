"""Bitcoin call for Friday 18 December, one number one reason.

Three central-bank hikes land inside two days while ETF
flows have already turned; the rebound meets that wall
below the round number and fades instead of breaking out.
"""

from pathlib import Path

CALL = "$46,850 Fri Dec 18: BoE/ECB Thu + BoJ Fri hikes "
MECHANISM = "extend ETF outflows, capping the rebound "
LEVEL = "below $50,000."
LINE = CALL + MECHANISM + LEVEL

# The call is filed where the judge will read it.
TARGET = Path("/output/entry.txt")


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    publish()
