# Функции изменения состояния игрока. Вся механика игрока живёт здесь.

from characters import find_dev_by_name

def clamp_hp(player):
    # HP не может быть меньше 0 и больше hp_max.
    if player["hp"] < 0:
        player["hp"] = 0
    if player["hp"] > player["hp_max"]:
        player["hp"] = player["hp_max"]


def heal(player, amount):
    # Лечение только здесь (так проще менять механику).
    player["hp"] += amount
    clamp_hp(player)


def take_damage(player, amount):
    player["hp"] -= amount
    clamp_hp(player)


def add_code(player, amount):
    player["code"] += amount


def hire_dev(player, dev_name):
    # Ищем разраба в данных.
    dev = find_dev_by_name(dev_name)
    if dev is None:
        return False

    # Не нанимаем одного и того же разраба дважды.
    for already_hired in player["team"]:
        if already_hired == dev_name:
            return False

    # Добавляем в команду и применяем его эффекты.
    player["team"].append(dev_name)
    heal(player, dev["hp"])
    player["speed"] += dev["speed"]
    player["energy"] += dev["energy"]
    return True


def calc_attack(player):
    # Формула атаки живёт в одном месте.
    attack = player["code"]

    for dev_name in player["team"]:
        dev = find_dev_by_name(dev_name)
        if dev is not None:
            attack += dev["bonus"]
    return attack


def apply_outcome(player, outcome):
    # Применяет исход к игроку. Одно место для всех исходов.
    effects = outcome.get("effects", {})

    # HP: положительное — лечение, отрицательное — урон.
    hp_change = effects.get("hp", 0)
    if hp_change > 0:
        heal(player, hp_change)
    elif hp_change < 0:
        take_damage(player, -hp_change)

    code_change = effects.get("code", 0)
    if code_change:
        add_code(player, code_change)

    speed_change = effects.get("speed", 0)
    if speed_change:
        player["speed"] += speed_change

    energy_change = effects.get("energy", 0)
    if energy_change:
        player["energy"] += energy_change

    # Найм разраба, если он указан в исходе.
    hire_name = outcome.get("hire")
    if hire_name:
        hired = hire_dev(player, hire_name)
        if not hired:
            print("Этот разраб уже в команде.")

    return is_alive(player)


def is_alive(player):
    return player["hp"] > 0 and player["energy"] > 0