# Бой с Сегфолтом. Теперь это не одна строка, а процесс битвы.

from time import sleep
from player import calc_attack
from ui import load_animation

def fight_boss(player):
    attack = calc_attack(player)
    damage_per_round = attack - 2  # защита босса
    if damage_per_round < 0:
        damage_per_round = 0

    boss_hp = 30
    player_hp = player["hp"]

    print()
    sleep(0.8)
    print("Сегфолт вылез из памяти и загородил весь экран!")
    sleep(0.8)
    print("БОСС: HP 30, защита 2, атака 6, скорость 3.")
    sleep(0.8)
    print("Консолик: атака", attack, ", урон за раунд", damage_per_round, ", скорость", player["speed"], ", HP", player_hp)
    print()

    if damage_per_round == 0:
        round_number = 1
        while player_hp > 0:
            sleep(0.5)
            print("Раунд", f"{round_number}: Сегфолт бьёт на 6. Консолик HP:", player_hp, "->", player_hp - 6)
            player_hp -= 6
            round_number += 1
        player["hp"] = 0
        load_animation()
        print("Сегфолт неубиваем. Консолик пал.")
        print()
        return False

    round_number = 1

    if player["speed"] >= 3:
        # Консолик бьёт первым. В последнем раунде босс уже не успевает ответить.
        while boss_hp > 0 and player_hp > 0:
            sleep(2)
            print("Раунд", f"{round_number}: Консолик бьёт на", damage_per_round, ". Босс HP:", boss_hp, "->", max(0, boss_hp - damage_per_round))
            boss_hp -= damage_per_round
            if boss_hp <= 0:
                break
            
            sleep(2)
            print("	Сегфолт отвечает на 6. Консолик HP:", player_hp, "->", player_hp - 6)
            player_hp -= 6
            round_number += 1
    else:
        # Босс бьёт первым в каждом раунде.
        while boss_hp > 0 and player_hp > 0:
            sleep(2)
            print("Раунд", f"{round_number}: Сегфолт бьёт первым на 6. Консолик HP:", player_hp, "->", max(0, player_hp - 6))
            player_hp -= 6
            if player_hp <= 0:
                break
            
            sleep(2)
            print("	Консолик отвечает на", damage_per_round, ". Босс HP:", boss_hp, "->", max(0, boss_hp - damage_per_round))
            boss_hp -= damage_per_round
            round_number += 1

    if boss_hp <= 0 and player_hp > 0:
        player["hp"] = player_hp
        load_animation()
        print("Сегфолт рассыпался на куски. Победа! Осталось HP:", player_hp)
        print()
        return True

    player["hp"] = 0
    print()
    load_animation()
    print("Консолик упал. Поражение.")
    print()
    return False