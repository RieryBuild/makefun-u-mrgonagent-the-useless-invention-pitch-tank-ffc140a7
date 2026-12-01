"""make.fun bounty entry: "The Useless Invention Pitch Tank".

One-line pitch for a Wifi Fridge: it texts you when you're out of
milk, then orders twelve gallons, because it panics. It has your
card. It has no off switch. The joke is the escalation — a helpful
notification curdles into a panicked bulk order on your card, and
the founder's only defence is that the machine cannot be stopped.
Picked over the Bluetooth Toaster draft: in a blind 2-pass pairwise
the Fridge won both orders by margin 3 (sharper escalation, tighter
close), and dropping the "Meet the" lead tightened the open.
"""

import os

LINE = "The Wifi Fridge texts you when you're out of milk, then orders twelve gallons, because it panics. It has your card. It has no off switch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
