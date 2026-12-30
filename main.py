"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The bus speaks in clause one. The leverage is clean to parse: the rider
told his boss the bus broke down yesterday, while he was home fitting
coats on Mili, a 4.5 kg Teddy. Today the bus drives past to make that
lie true. One number, flip last, no explanation.
"""
import os


def get_line():
    # Revision: cut "your stop" repetition risk by keeping the stop in
    # the flip only; boss, yesterday's lie, coat-fitting evidence, then
    # the bus making the lie true today. Nothing explains the joke.
    lie = "You told your boss I broke down yesterday "
    evidence = "while you were home fitting coats on a 4.5 kg Teddy, "
    flip = "so today I drove past your stop to make the lie true."
    return lie + evidence + flip


def main():
    line = get_line()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
