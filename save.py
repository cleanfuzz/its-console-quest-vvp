# Сохранение и загрузка. Просто json в файл, без заморочек.

import json
import os


SAVE_FILE = "save.json"


def save_game(player, stage_index):
    # Сохраняем состояние. Если файл не создастся, просто плюём и идём дальше.
    data = {
        "player": player,
        "stage_index": stage_index,
    }
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        print("Прогресс сохранён.")
    except Exception:
        print("Не удалось сохранить прогресс, но игра продолжается.")


def load_game():
    # Если сохранения нет или оно битое, возвращаем None.
    if not os.path.exists(SAVE_FILE):
        return None
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except Exception:
        return None


def delete_save():
    try:
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
    except Exception:
        pass