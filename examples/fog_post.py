"""Fog Post | Deliver the island's mail in six moves before the tide turns."""

import argparse
import sys

ROADS = {
    "wharf": ("loft", "mill"),
    "loft": ("wharf", "pier"),
    "mill": ("wharf", "pier"),
    "pier": ("loft", "mill", "tower"),
    "tower": ("pier",),
}
RULES = r"""
           Loft (chart)
          /            \
     Wharf              Pier ---- Tower (tune)
          \            /
           Mill (cell)

Type a connected place to walk there. Pickups are automatic.
At the pier, type launch to pilot the mail boat with a chart and a cell.
Or type tune at the tower to spend the cell, then type ferry at the pier.
Each successful action costs one move. Blocked actions cost nothing.
Enter one or more words per line. Type quit to leave."""


class Route:
    def __init__(self):
        self.place = "wharf"
        self.moves = 6
        self.pickups = {"loft": "chart", "mill": "cell"}
        self.pack = set()
        self.tuned = False

    def show(self):
        gear = ", ".join(sorted(self.pack)) or "empty"
        radio = "on" if self.tuned else "off"
        print(f"\n{self.place.title()} | Moves left {self.moves} | Pack {gear} | Radio {radio}")
        actions = list(ROADS[self.place])
        if self.place == "tower" and not self.tuned:
            actions.append("tune")
        if self.place == "pier":
            actions.extend(["launch", "ferry"])
        print("Choices:", " / ".join(actions))

    def step(self, action):
        delivery = None
        if action in ROADS[self.place]:
            self.place = action
            item = self.pickups.pop(action, None)
            if item:
                self.pack.add(item)
                print(f"Packed the {item}.")
        elif self.place == "tower" and action == "tune" and not self.tuned:
            if "cell" not in self.pack:
                print("The radio needs a cell from the mill.")
                return False
            self.pack.remove("cell")
            self.tuned = True
            print("The ferry answers your call. Meet it at the pier.")
        elif self.place == "pier" and action == "launch":
            if not {"chart", "cell"} <= self.pack:
                print("The boat needs a chart and an unused cell.")
                return False
            delivery = "You steer through the shoals and deliver the mail."
        elif self.place == "pier" and action == "ferry":
            if not self.tuned:
                print("No ferry in sight. Call from the tower first.")
                return False
            delivery = "The ferry carries you and the mail to the island."
        else:
            print(f"Can't do '{action}' at the {self.place}.")
            return False

        self.moves -= 1
        if delivery:
            print(f"Won! {delivery} Moves left {self.moves}.")
            return True
        if not self.moves:
            print("Lost! The tide cuts off the island with the mail still in your pack.")
            return True
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=RULES,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("actions", nargs="*", help="Replay actions, or omit for live play")
    args = parser.parse_args()
    route = Route()
    print(__doc__, RULES, sep="\n")
    route.show()
    for line in args.actions or sys.stdin:
        for action in line.lower().split():
            if action == "quit" or route.step(action):
                return
            route.show()


if __name__ == "__main__":
    main()
