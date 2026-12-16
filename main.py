# Запуск квеста и основной цикл.

import sys

from characters import create_player
from player import apply_outcome
from stages import STAGES
from combat import fight_boss
from ui import show_greetings, show_stage, show_status, choose_action, choose_outcome, color, GREEN, RED, MINT
from save import load_game, save_game, delete_save


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    show_greetings()

    player = create_player()
    start_index = 0

    loaded = load_game()
    if loaded is not None:
        answer = input("Найдено сохранение. Загрузить? (y/n): ").strip().lower()
        if answer == "y":
            player = loaded["player"]
            start_index = loaded["stage_index"]

    # Проходим оставшиеся этапы.
    for index in range(start_index, len(STAGES)):
        if player["energy"] <= 0:
            print(color("Заряд закончился. Поражение.", RED))
            return

        stage = STAGES[index]
        show_stage(stage)
        show_status(player)

        player["energy"] -= 1
        action = choose_action()
        outcome = choose_outcome(stage["actions"][action])

        print("Результат:", outcome["result"])
        alive = apply_outcome(player, outcome)

        if not alive:
            print(color("Консолик потерял стабильность или заряд. Поражение.", RED))
            return

        save_game(player, index + 1)

    print()
    print(color("Финальный босс: Сегфолт (Segmentation Fault).", MINT))

    if fight_boss(player):
        print(color("Победа! Консолик стал полноценным приложением v1.0.", GREEN))
        print(color("[$_$] — ТЕПЕРЬ Я РЕЛИЗ-КАНДИДАТ, ЮХУУУ", GREEN))
        print("Осталось HP:", player["hp"])
        delete_save()
    else:
        print(color("Сегфолт победил. Поражение.", RED))


if __name__ == "__main__":
    main()
