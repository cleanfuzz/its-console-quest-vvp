# Бой Консолика с Сегфолтом.

from time import sleep

from config import BOSS_HP, BOSS_DEFENSE, BOSS_ATTACK, BOSS_SPEED
from player import calc_attack, take_damage
from ui import load_animation


def fight_boss(player):
    attack = calc_attack(player)
    damage = max(0, attack - BOSS_DEFENSE)
    boss_hp = BOSS_HP
    player_first = player["speed"] >= BOSS_SPEED

    print()
    print("Сегфолт вылез из памяти и загородил весь экран!")
    print("БОСС: HP", BOSS_HP, ", защита", BOSS_DEFENSE,
          ", атака", BOSS_ATTACK, ", скорость", BOSS_SPEED)
    print("Консолик: атака", attack, ", урон", damage,
          ", скорость", player["speed"], ", HP", player["hp"])
    print()

    round_number = 1

    while boss_hp > 0 and player["hp"] > 0:
        print("Раунд", round_number)
        sleep(0.4)

        # Если скорость меньше, первым бьёт Сегфолт.
        if not player_first:
            old_hp = player["hp"]
            take_damage(player, BOSS_ATTACK)
            print("Сегфолт бьёт на", BOSS_ATTACK, ". HP:", old_hp, "->", player["hp"])

            if player["hp"] == 0:
                break

        old_boss_hp = boss_hp
        boss_hp = max(0, boss_hp - damage)
        print("Консолик бьёт на", damage, ". HP босса:", old_boss_hp, "->", boss_hp)

        if boss_hp == 0:
            break

        if player_first:
            sleep(0.4)
            old_hp = player["hp"]
            take_damage(player, BOSS_ATTACK)
            print("Сегфолт отвечает на", BOSS_ATTACK, ". HP:", old_hp, "->", player["hp"])

        round_number += 1

    print()
    load_animation()

    if boss_hp == 0 and player["hp"] > 0:
        print("Сегфолт рассыпался на куски. Победа! Осталось HP:", player["hp"])
        return True

    print("Консолик упал. Поражение.")
    return False
