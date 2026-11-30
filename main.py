# Запуск игры. Сохранения, цвета, главный цикл.

import sys
from time import sleep
from characters import create_player
from player import apply_outcome, is_alive
from stages import STAGES
from combat import fight_boss
from ui import show_greetings, show_stage, show_status, choose_action, choose_outcome, color
from save import load_game, save_game, delete_save


def main():
    sys.stdout.reconfigure(encoding="utf-8")

    show_greetings()

    # Пробуем загрузить сохранение.
    loaded = load_game()
    if loaded is not None:
        answer = input("Найдено сохранение. Загрузить? (y/n): ").strip().lower()
        if answer == "y":
            player = loaded["player"]
            start_index = loaded["stage_index"]
        else:
            player = create_player()
            start_index = 0
    else:
        player = create_player()
        start_index = 0

    # Основной цикл по этапам.
    for index in range(start_index, len(STAGES)):
        stage = STAGES[index]
        show_stage(stage)

        if player["energy"] <= 0:
            print(color("Заряд закончился. Поражение.", "\033[91m"))
            return

        player["energy"] -= 1
        show_status(player)
        sleep(2)
        print()
        action_name = choose_action()
        outcomes = stage["actions"][action_name]
        chosen_outcome = choose_outcome(outcomes)

        result_text = chosen_outcome.get("result")
        print("Результат:", result_text)
        alive = apply_outcome(player, chosen_outcome)
        sleep(2)
        # Сохраняем прогресс после этапа.
        save_game(player, index + 1)
        sleep(2)
        if not alive:
            print(color("Стабильность упала до 0. Программа упала. Поражение.", "\033[91m"))
            return

    print()
    print(color("Финальный босс: Сегфолт (Segmentation Fault).", "\033[95m"))

    win = fight_boss(player)
    if win:
        print(color("Победа! Консолик стал полноценным приложением v1.0.", "\033[92m"))
        print(color("[$_$] — ТЕПЕРЬ Я РЕЛИЗ-КАНДИДАТ, ЮХУУУ", "\033[92m"))
        print("Осталось HP:", player["hp"])
        delete_save()
    else:
        print(color("Сегфолт победил. Поражение.", "\033[91m"))


if __name__ == "__main__":
    main()