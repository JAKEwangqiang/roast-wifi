"""One Line, No Mercy: Roast Your Wi-Fi.

One line, at most 180 characters, roasting your own Wi-Fi network
and the way it keeps betraying you.
"""

import os


def line():
    """Return the Wi-Fi roast."""
    # Full bars, zero shame, perfect timing for no one.
    return "My Wi-Fi has full bars and zero shame: it drops during every call that matters and works perfectly at 3 a.m. for no one."


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
