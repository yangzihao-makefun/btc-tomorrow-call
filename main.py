import os

TEXT = (
    "Tomorrow BTC squeezes toward $49,800 as oversold positioning and "
    "short covering meet thin liquidity after the fear washout, with "
    "spot bids returning under $47,000. The call is dead below $45,900, "
    "where the bounce structure breaks and sellers regain control."
)


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
