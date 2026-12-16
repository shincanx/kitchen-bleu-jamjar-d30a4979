import os

TEXT = """24g Bleu, Weighed in a Jam Jar (15%)
Tare a clean jam jar on a kitchen scale: top - lemon 0.6g, mint 0.2g; heart - grapefruit 0.6g, ginger 0.5g; base - cedarwood 0.8g, sandalwood 0.5g, incense 0.4g; perfumer's alcohol 20.4g. Oils 3.6g + alcohol 20.4g = 24.0g.
1. Put the base oils in the jar with half the alcohol and swirl until the incense clears.
2. Add grapefruit and ginger, then lemon and mint; add the rest of the alcohol, seal and shake 10 seconds.
3. Label with the date and macerate 21 days in a dark cupboard away from heat; shake daily for a week, then weekly.
Patch test: dab one drop on your inner forearm, wait 24 hours, and wash off and skip it if it itches or reddens; keep that spot out of sun that day.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
