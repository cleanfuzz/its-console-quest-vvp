# Изменение характеристик Консолика.

from characters import find_dev_by_name


def clamp_hp(player):
    # Стабильность не должна выходить за границы.
    if player["hp"] < 0:
        player["hp"] = 0

    if player["hp"] > player["hp_max"]:
        player["hp"] = player["hp_max"]


def heal(player, amount):
    player["hp"] += amount
    clamp_hp(player)


def take_damage(player, amount):
    player["hp"] -= amount
    clamp_hp(player)


def add_code(player, amount):
    player["code"] += amount


def hire_dev(player, dev_name):
    dev = find_dev_by_name(dev_name)
    if dev is None:
        return False

    # Один и тот же разраб не может вступить в команду дважды.
    for hired_dev in player["team"]:
        if hired_dev == dev_name:
            return False

    player["team"].append(dev_name)
    heal(player, dev["hp"])
    player["speed"] += dev["speed"]
    player["energy"] += dev["energy"]
    return True


def calc_attack(player):
    attack = player["code"]

    # К коду прибавляем бонусы всей команды.
    for dev_name in player["team"]:
        dev = find_dev_by_name(dev_name)
        if dev is not None:
            attack += dev["bonus"]

    return attack


def apply_outcome(player, outcome):
    # Применяем изменения после выбранного действия.
    effects = outcome.get("effects", {})
    hp_change = effects.get("hp", 0)

    if hp_change > 0:
        heal(player, hp_change)
    elif hp_change < 0:
        take_damage(player, -hp_change)

    add_code(player, effects.get("code", 0))
    player["speed"] += effects.get("speed", 0)
    player["energy"] += effects.get("energy", 0)

    dev_name = outcome.get("hire")
    if dev_name and not hire_dev(player, dev_name):
        print("Не удалось нанять разраба:", dev_name)

    return is_alive(player)


def is_alive(player):
    return player["hp"] > 0 and player["energy"] > 0
