import os

LINE = "AI agents will likely settle in stablecoins and save in Bitcoin in 2027, their rebalancing treasuries keeping BTC between $100k and $250k."

def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry must be 1-200 nonblank chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)

if __name__ == "__main__":
    main()
