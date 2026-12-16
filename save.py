# Сохранение и загрузка прогресса.

import json
import os

from characters import find_dev_by_name
from stages import STAGES


SAVE_FILE = "save.json"


def save_game(player, stage_index):
    data = {
        "player": player,
        "stage_index": stage_index,
    }

    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        print("Прогресс сохранён.")
    except OSError:
        print("Не удалось сохранить прогресс. Игра продолжается.")


def load_game():
    if not os.path.exists(SAVE_FILE):
        return None

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        player = data["player"]
        stage_index = data["stage_index"]

        # Проверяем данные, чтобы повреждённый файл не уронил игру.
        for key in ("hp", "hp_max", "code", "speed", "energy"):
            if type(player[key]) is not int:
                return None

        if type(stage_index) is not int or not 0 <= stage_index <= len(STAGES):
            return None

        if not 0 < player["hp"] <= player["hp_max"] or player["energy"] <= 0:
            return None

        if not isinstance(player["team"], list):
            return None

        for dev_name in player["team"]:
            if not isinstance(dev_name, str) or find_dev_by_name(dev_name) is None:
                return None

        return data
    except (OSError, ValueError, KeyError, TypeError):
        return None


def delete_save():
    try:
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
    except OSError:
        print("Не удалось удалить сохранение.")
