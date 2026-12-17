"""Night Watch | Keep two weather observers on the air until relief arrives."""

import argparse
import sys

CREW = ("Ada", "Bo")
SUPPLIES = ("food", "water")
# All quantities are counted in halves. Cold watches cost food, dry ones water.
FORECAST = ("cold", "dry", "cold")
RULES = """Each observer needs 0.5 food and 0.5 water per night, counting reserves.
The guard uses an extra 0.5 food on cold nights or 0.5 water on dry nights.
Spare portions carry over. Assign a guard each night or raiders will attack.

1 Ada's food    2 Ada's water    3 Bo's food    4 Bo's water
Each key cycles 0 -> 0.5 -> 1 -> 0. Type a or b to assign the guard.
Press Enter after your keys. Use n to spend the rations and end the night.
For example, 1234a drafts half of each and puts Ada on watch. Use q to quit."""


def portions(pair):
    food, water = pair
    return f"{food / 2:>4g} {water / 2:>5g}"


class Camp:
    def __init__(self):
        self.night = 0
        self.stock = [7, 6]
        self.reserve = [1, 0, 0, 1]
        self.draft = [0] * 4
        self.guard = None

    def show(self):
        print(f"\nNight {self.night + 1} of {len(FORECAST)} | "
              f"Weather ahead: {' -> '.join(FORECAST[self.night:])}")
        print(f"Stores: {self.stock[0] / 2:g} food, {self.stock[1] / 2:g} water")
        print("         Reserve       Draft")
        print("        food water   food water")
        for i, name in enumerate(CREW):
            pair = slice(2 * i, 2 * i + 2)
            duty = "  <- guard" if i == self.guard else ""
            print(f"{name:<8}{portions(self.reserve[pair])}   {portions(self.draft[pair])}{duty}")

    def settle(self):
        cost = [sum(self.draft[i::2]) for i in range(2)]
        for i, used in enumerate(cost):
            if used > self.stock[i]:
                print(f"Over budget on {SUPPLIES[i]}. Adjust the draft and try n again.")
                return False
        if self.guard is None:
            print("Lost! Raiders attacked the unguarded station.")
            return True

        needs = [1] * 4
        extra = 0 if FORECAST[self.night] == "cold" else 1
        needs[2 * self.guard + extra] += 1
        remaining = [saved + given - need
                     for saved, given, need in zip(self.reserve, self.draft, needs)]
        for i, left in enumerate(remaining):
            if left < 0:
                print(f"Lost! {CREW[i // 2]} ran short of {SUPPLIES[i % 2]}.")
                return True

        self.reserve = remaining
        self.stock = [left - used for left, used in zip(self.stock, cost)]
        self.night += 1
        print(f"{CREW[self.guard]} kept the station safe through night {self.night}.")
        if self.night == len(FORECAST):
            print("Won! The relief crew heard your signal.")
            return True
        self.guard = None
        self.draft = [0] * 4
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=RULES,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("keys", nargs="*", help="Replay key groups, or omit for live play")
    args = parser.parse_args()
    camp = Camp()
    print(__doc__, RULES, sep="\n")
    camp.show()
    for line in args.keys or sys.stdin:
        keys = "".join(line.lower().split())
        if set(keys) - set("1234abnq"):
            print("Unknown key. Use 1-4, a, b, n or q.")
            continue
        for key in keys:
            if key == "q":
                return
            if key == "n":
                if camp.settle():
                    return
            elif key in "ab":
                camp.guard = "ab".index(key)
            else:
                i = int(key) - 1
                camp.draft[i] = (camp.draft[i] + 1) % 3
        camp.show()


if __name__ == "__main__":
    main()
