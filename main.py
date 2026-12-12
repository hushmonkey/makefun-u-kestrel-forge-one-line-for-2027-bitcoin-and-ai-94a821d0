import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PREDICTION_TEXT = "By end-2027 agents will settle daily spending in stablecoins and sweep leftovers into Bitcoin, with BTC closing between $110k and $190k."
MINIMUM_CHARS = 1
MAXIMUM_CHARS = 200
OUTPUT_ENV_NAME = "MAKEFUN_OUTPUT_DIR"
ENTRY_FILENAME = "entry.txt"


def entry_text_is_valid(text):
    return MINIMUM_CHARS <= len(text) <= MAXIMUM_CHARS and bool(text.strip())


def resolve_output_directory():
    selected = os.environ.get(OUTPUT_ENV_NAME)
    return selected if selected else "/output"


def write_entry_file():
    """Write the single 2027 prediction line, keeping the sealed-scorer gate honest."""
    if not entry_text_is_valid(PREDICTION_TEXT):
        raise ValueError("prediction must hold between 1 and 200 visible characters")
    destination_dir = resolve_output_directory()
    os.makedirs(destination_dir, exist_ok=True)
    destination_path = os.path.join(destination_dir, ENTRY_FILENAME)
    with open(destination_path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION_TEXT)


if __name__ == "__main__":
    write_entry_file()
