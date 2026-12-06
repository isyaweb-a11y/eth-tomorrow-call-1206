"""Write the ETH forecast entry.

The call was made from the live tape on 6 December 2026: ETH had
swept the $1,243 area after a steep weekly fall and was trading near
$1,335.  The entry is intentionally one view, with a mechanism and a
level that would prove it wrong.
"""

from pathlib import Path


CALL = (
    "ETH bounces to $1,420 tomorrow. The $1,243 sweep flushed leveraged "
    "longs after a 19% weekly fall; with spot near $1,335, thin Sunday "
    "books and shorts crowded into the $1,312 pivot mean reclaiming "
    "$1,390 forces cover-buying toward the $1,424 high. "
    "Invalid on an hourly close below $1,276, which reopens $1,245."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
