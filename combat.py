# Бой с Сегфолтом. Формулы из задания.
import math
from player import calc_attack
def fight_boss(player):
    attack = calc_attack(player)
    damage_per_round = attack - 2  # защита босса B = 2
    if damage_per_round < 0:
        damage_per_round = 0

    # Если урон за раунд 0, босса не убить.
    if damage_per_round == 0:
        return False

    rounds = math.ceil(30 / damage_per_round)  # HP_b = 30

    # Скорость решает, бьёт ли босс в последнем раунде.
    if player["speed"] >= 3:
        damage_to_player = (rounds - 1) * 6
    else:
        damage_to_player = rounds * 6

    if player["hp"] > damage_to_player:
        player["hp"] -= damage_to_player
        return True

    player["hp"] = 0
    return False