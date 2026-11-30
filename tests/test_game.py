# Простые тесты на стандартном unittest, без внешних зависимостей.

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from characters import create_player
from player import apply_outcome, is_alive, calc_attack, take_damage
from stages import STAGES
from combat import fight_boss


class TestGame(unittest.TestCase):
    def test_winning_path(self):
        player = create_player()

        stage = STAGES[0]
        outcome = stage["actions"]["Читать документацию"][0]
        player["energy"] -= 1
        apply_outcome(player, outcome)

        stage = STAGES[1]
        outcome = stage["actions"]["Позвать на помощь"][0]
        player["energy"] -= 1
        apply_outcome(player, outcome)

        stage = STAGES[2]
        outcome = stage["actions"]["Исследовать"][0]
        player["energy"] -= 1
        apply_outcome(player, outcome)

        stage = STAGES[3]
        outcome = stage["actions"]["Позвать на помощь"][0]
        player["energy"] -= 1
        apply_outcome(player, outcome)

        self.assertEqual(player["code"], 5)
        self.assertEqual(player["speed"], 3)
        self.assertEqual(calc_attack(player), 10)
        self.assertEqual(player["energy"], 1)

        win = fight_boss(player)
        self.assertTrue(win)
        self.assertEqual(player["hp"], 2)

    def test_energy_defeat(self):
        player = create_player()
        player["energy"] = 1
        player["energy"] -= 1
        self.assertEqual(player["energy"], 0)
        self.assertFalse(is_alive(player))

    def test_hp_defeat(self):
        player = create_player()
        player["hp"] = 5
        take_damage(player, 10)
        self.assertEqual(player["hp"], 0)
        self.assertFalse(is_alive(player))


if __name__ == "__main__":
    unittest.main()