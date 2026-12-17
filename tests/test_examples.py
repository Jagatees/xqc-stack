"""Play the examples through their public terminal interfaces."""

from pathlib import Path
import subprocess
import sys
import unittest

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def play(game, *actions, stdin=""):
    return subprocess.run(
        [sys.executable, EXAMPLES / f"{game}.py", *actions],
        input=stdin, capture_output=True, text=True, check=True, timeout=5,
    ).stdout


class NightWatchTests(unittest.TestCase):
    def test_independent_half_full_empty_cycles(self):
        for i, key in enumerate("1234"):
            with self.subTest(key=key):
                output = play("night_watch", key, key, key)
                rows = [line.split()[3:5] for line in output.splitlines()
                        if line.startswith(("Ada ", "Bo "))]
                for tap, value in enumerate(("0", "0.5", "1", "0")):
                    draft = ["0"] * 4
                    draft[i] = value
                    self.assertEqual(rows[2 * tap] + rows[2 * tap + 1], draft)

    def test_reserves_and_live_replay(self):
        keys = ["1234an", "1234bn", "11234an"]
        replay = play("night_watch", *keys)
        self.assertIn("Stores: 1.5 food, 1 water", replay)
        self.assertIn("Won!", replay)
        self.assertEqual(play("night_watch", stdin="\n".join(keys)), replay)

    def test_guard_resets_every_night(self):
        for start in [(), ("1234an",), ("1234an", "1234bn")]:
            with self.subTest(start=start):
                self.assertIn("Raiders attacked", play("night_watch", *start, "1234n"))

    def test_weather_changes_guard_cost(self):
        self.assertIn("Bo ran short of food", play("night_watch", "1234bn"))
        self.assertIn("Ada ran short of water", play("night_watch", "1234an", "1234an"))

    def test_overspending_keeps_the_draft_editable(self):
        output = play("night_watch", "1234an", "1234bn", "112234an", "22n")
        self.assertIn("Over budget on water", output)
        self.assertIn("Won!", output)


class FogPostTests(unittest.TestCase):
    def test_launch_needs_both_items(self):
        for start, other in [("loft", "mill"), ("mill", "loft")]:
            with self.subTest(start=start):
                output = play("fog_post", start, "pier", "launch", other, "pier", "launch")
                self.assertIn("needs a chart and an unused cell", output)
                self.assertIn("Won! You steer", output)
                self.assertIn("Moves left 1.", output)

    def test_ferry_on_last_move_and_blocked_actions(self):
        words = "mill pier ferry tower tune pier ferry"
        output = play("fog_post", *words.split())
        self.assertIn("No ferry in sight", output)
        self.assertIn("Won! The ferry", output)
        self.assertIn("Moves left 0.", output)
        self.assertEqual(play("fog_post", stdin=words), output)

    def test_no_cell_no_signal(self):
        output = play("fog_post", "loft", "pier", "tower", "tune")
        self.assertIn("radio needs a cell", output)
        self.assertIn("Tower | Moves left 3 | Pack chart | Radio off", output)

    def test_tide_ends_play_and_cell_does_not_respawn(self):
        output = play("fog_post", "mill", "pier", "tower", "tune", "pier", "mill", "pier")
        self.assertEqual(output.count("Packed the cell"), 1)
        self.assertIn("Lost! The tide", output)
        self.assertNotIn("Moves left 0", output)


if __name__ == "__main__":
    unittest.main()
