# Данные 4 этапов. Короткий текст показывается в меню, а собственно result — только после выбора.


def outcome(text, result="", code=0, hp=0, speed=0, energy=0, hire=None):
    # text — короткая подпись для меню.
    # result — что именно произошло, показывать только после выбора.
    return {
        "text": text,
        "result": result,
        "effects": {"code": code, "hp": hp, "speed": speed, "energy": energy},
        "hire": hire,
    }


STAGES = [
    {
        "id": 1,
        "name": "Командная строка",
        "version": "v0.1",
        "avatar": "[>_ ]",
        "actions": {
            "Исследовать": [
                outcome("ls", result="ls: C+1", code=1),
                outcome("cd ..", result="cd ..: тупик, ничего"),
                outcome("rm -rf", result="rm -rf: HP-10", hp=-10),
            ],
            "Отдохнуть": [
                outcome("кофе", result="кофе: E+2", energy=2),
                outcome("спящий режим", result="спящий режим: HP+5", hp=5),
                outcome("залип в соцсетях", result="залип в соцсетях: E-1", energy=-1),
            ],
            "Читать документацию": [
                outcome("man ls", result="man ls: C+2", code=2),
                outcome("чтение на английском", result="чтение на английском: C+1", code=1),
                outcome("совет со Stack Overflow", result="совет со Stack Overflow: V+1", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Вася-Стажёр", result="Вася-Стажёр", hire="Вася-Стажёр"),
                outcome("Админ Борис", result="Админ Борис", hire="Админ Борис"),
                outcome("Гена-Линуксоид", result="Гена-Линуксоид", hire="Гена-Линуксоид"),
            ],
        },
    },
    {
        "id": 2,
        "name": "Лес папок",
        "version": "v0.5",
        "avatar": "[>_<]",
        "actions": {
            "Исследовать": [
                outcome("find . -name '*.py'", result="find . -name '*.py': C+1", code=1),
                outcome("ls -la", result="ls -la: скрытый файл найден, C+1", code=1),
                outcome("symlink-петля в неверной папке", result="symlink-петля в неверной папке: HP-5", hp=-5),
            ],
            "Отдохнуть": [
                outcome("перерыв у костра", result="перерыв у костра: E+2", energy=2),
                outcome("спать под деревом", result="спать под деревом: HP+5", hp=5),
                outcome("потерялся в лесу", result="потерялся в лесу: E-1", energy=-1),
            ],
            "Читать документацию": [
                outcome("man find", result="man find: C+2", code=2),
                outcome("README.md", result="README.md: C+1", code=1),
                outcome("alias", result="alias: V+1", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Лена-Тестировщица", result="Лена-Тестировщица", hire="Лена-Тестировщица"),
                outcome("Маша-Фронтенд", result="Маша-Фронтенд", hire="Маша-Фронтенд"),
                outcome("Олег-Бэкендер", result="Олег-Бэкендер", hire="Олег-Бэкендер"),
            ],
        },
    },
    {
        "id": 3,
        "name": "Река потоков (stdin/stdout)",
        "version": "v0.9",
        "avatar": "[^_^]",
        "actions": {
            "Исследовать": [
                outcome("кусок кода в stdout", result="кусок кода в stdout: C+3, V+1", code=3, speed=1),
                outcome("wc -c", result="wc -c: C+1", code=1),
                outcome("tail -f завис в потоке", result="tail -f завис в потоке: E-1", energy=-1),
            ],
            "Отдохнуть": [
                outcome("курортный отдых", result="курортный отдых: E+2", energy=2),
                outcome("очистить буфер", result="очистить буфер: HP+5", hp=5),
                outcome("залип в соцсетях вниз по реке", result="залип в соцсетях вниз по реке: E-1", energy=-1),
            ],
            "Читать документацию": [
                outcome("man read", result="man read: C+2", code=2),
                outcome("man write", result="man write: C+1", code=1),
                outcome("man tty", result="man tty: V+1", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Дима-DevOps", result="Дима-DevOps", hire="Дима-DevOps"),
                outcome("Аня-Аналитик", result="Аня-Аналитик", hire="Аня-Аналитик"),
                outcome("спам-бот", result="спам-бот: E-1", energy=-1),
            ],
        },
    },
    {
        "id": 4,
        "name": "Серверная (босс)",
        "version": "v1.0",
        "avatar": "[$_$]",
        "actions": {
            "Исследовать": [
                outcome("резервный конфиг найден", result="резервный конфиг найден: C+1", code=1),
                outcome("journalctl -xe подсказал фикс", result="journalctl -xe подсказал фикс: C+2", code=2),
                outcome("принудительный reboot", result="принудительный reboot: HP-5", hp=-5),
            ],
            "Отдохнуть": [
                outcome("технический перерыв", result="технический перерыв: E+2", energy=2),
                outcome("перезагрузка сервиса", result="перезагрузка сервиса: HP+5", hp=5),
                outcome("ночное дежурство запутало", result="ночное дежурство запутало: E-1", energy=-1),
            ],
            "Читать документацию": [
                outcome("man systemd", result="man systemd: C+2", code=2),
                outcome("man nginx", result="man nginx: C+1", code=1),
                outcome("man sync", result="man sync: V+1", speed=1),
            ],
            "Позвать на помощь": [
                outcome("Сеньор Пётр", result="Сеньор Пётр", hire="Сеньор Пётр"),
                outcome("Тимлид Ирина", result="Тимлид Ирина", hire="Тимлид Ирина"),
                outcome("все на созвоне", result="все на созвоне: ничего не происходит"),
            ],
        },
    },
]