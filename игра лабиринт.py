from random import randint, choice


# --- Комнаты и события ---
def pusto():
    print('Увы, в этой комнате ничего нет.')


def cunduk1():
    # Огнестрельное оружие (list comprehension)
    pool = [item for item in ['ak-47', 'm4a4', 'p90', 'mp7', 'p250', 'glock18']]
    return choice(pool)


def cunduk2():
    # Амуниция
    pool = [
        item
        for item in [
            'шлем',
            'бронежилет',
            'боевая маска',
            'военная куртка',
            'маска для хэллоуина',
            'футболка',
        ]
    ]
    return choice(pool)


def cunduk3():
    # Оружие ближнего боя
    pool = [item for item in ['меч', 'нож', 'топор', 'копье', 'дубинка']]
    return choice(pool)


def monstr_ili_lovushka(zdorovie, inventar):
    uron = randint(10, 25)
    if 'бронежилет' in inventar:
        uron = max(5, uron - 7)
        print('Бронежилет смягчил удар!')
    elif 'меч' in inventar or 'нож' in inventar:
        uron = max(5, uron - 5)
        print('Ты отбился оружием ближнего боя, но всё равно получил урон!')

    if randint(0, 1) == 0:
        print(f'Вы встретили монстра, сочувствую(( Вы потеряли {uron} HP.')
    else:
        print(f'Вы попали в ловушку! Вы потеряли {uron} HP.')

    zdorovie -= uron
    return max(0, zdorovie)


def kluch(inventar):
    print('ПОЗДРАВЛЯЮ, вы нашли ключ! Теперь вы можете открыть сундук.')
    inventar.append('ключ')


# --- Меню инвентаря ---
def upravlenie_inventarem(inventar):
    while True:
        print('\n--- ИНВЕНТАРЬ ---')
        if not inventar:
            print('Инвентарь пуст.')
        else:
            print('Текущий инвентарь:', ', '.join(inventar))
            print('Первые 3 предмета (срез):', inventar[:3])

        print('1 - Найти предмет (in, index)')
        print('2 - Выбросить конкретный предмет (remove)')
        print('3 - Удалить предмет по номеру или последний (pop)')
        print('4 - Отсортировать инвентарь (sort)')
        print('5 - Развернуть список инвентаря (reverse)')
        print('6 - Показать копию инвентаря (copy)')
        print('0 - Продолжить путь')

        vib = input('Выберите действие: ').strip()

        if vib == '1':
            predmet = input('Какой предмет ищем? ').strip()
            if predmet in inventar:
                idx = inventar.index(predmet)
                print(f'Предмет "{predmet}" найден на позиции {idx + 1} (индекс {idx}).')
            else:
                print(f'Предмета "{predmet}" нет в инвентаре.')

        elif vib == '2':
            predmet = input('Какой предмет выбросить? ').strip()
            if predmet in inventar:
                inventar.remove(predmet)
                print(f'Выброшено: {predmet}')
            else:
                print('Такого предмета нет в инвентаре.')

        elif vib == '3':
            if not inventar:
                print('Удалять нечего, инвентарь пуст.')
            else:
                num_str = input('Введите номер предмета (или оставьте пустым для последнего): ').strip()
                if num_str == '':
                    udaleno = inventar.pop()
                    print(f'Удалён последний предмет: {udaleno}')
                elif num_str.isdigit():
                    idx = int(num_str) - 1
                    if 0 <= idx < len(inventar):
                        udaleno = inventar.pop(idx)
                        print(f'Удалён предмет: {udaleno}')
                    else:
                        print('Неверный номер.')
                else:
                    print('Введите число или пустую строку.')

        elif vib == '4':
            inventar.sort()
            print('Инвентарь отсортирован по алфавиту:', inventar)

        elif vib == '5':
            inventar.reverse()
            print('Инвентарь развёрнут:', inventar)

        elif vib == '6':
            kopiya = inventar.copy()
            print('Копия инвентаря (copy):', kopiya)

        elif vib == '0':
            break
        else:
            print('Неизвестная команда.')


def simvol_komnaty(sob):
    if sob == 0:
        return '.'
    if sob in (1, 2, 3):
        return 'С'
    if sob == 4:
        return '!'
    if sob == 5:
        return 'К'
    if sob == 6:
        return 'П'
    if sob == 7:
        return 'В'
    if sob == -1:
        return 'x'
    return '*'


def obrabotat_komnatu(sob, x, y, razmer, karta_komnat, labirint, inventar, zdorovie, perviy_vizit):
    """Возвращает (zdorovie, x, y, igra_okonchena, pobeda)."""
    if not perviy_vizit:
        print('(Вы уже бывали в этой комнате — её тип сохранён на карте.)')

    if sob == -1:
        print('Этот сундук уже пуст — вы забрали из него всё ранее.')

    elif sob == 0:
        pusto()

    elif sob == 1:
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с огнестрельным оружием!')
        if 'ключ' in inventar:
            mnenie = input('Вы хотите его открыть? (да / нет): ').strip().lower()
            if mnenie == 'да':
                naydeno = [cunduk1(), 'патроны']
                inventar.extend(naydeno)
                print('Вы добавили в инвентарь (extend):', ', '.join(naydeno))
                karta_komnat[y][x] = -1
                labirint[y][x] = 'i'
        else:
            print('Увы, у вас нет ключа, откроете в другой раз.')

    elif sob == 2:
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с амуницией!')
        if 'ключ' in inventar:
            mnenie = input('Вы хотите его открыть? (да / нет): ').strip().lower()
            if mnenie == 'да':
                predmet = cunduk2()
                inventar.append(predmet)
                print('Вы нашли (append):', predmet)
                karta_komnat[y][x] = -1
                labirint[y][x] = 'i'
        else:
            print('Увы, у вас нет ключа, откроете в другой раз.')

    elif sob == 3:
        print('ПОЗДРАВЛЯЮ, вы нашли сундук с оружием ближнего боя!')
        if 'ключ' in inventar:
            mnenie = input('Вы хотите его открыть? (да / нет): ').strip().lower()
            if mnenie == 'да':
                predmet = cunduk3()
                inventar.append(predmet)
                print('Вы нашли (append):', predmet)
                karta_komnat[y][x] = -1
                labirint[y][x] = 'i'
        else:
            print('Увы, у вас нет ключа, откроете в другой раз.')

    elif sob == 4:
        zdorovie = monstr_ili_lovushka(zdorovie, inventar)
        if zdorovie <= 0:
            print('\nВаше здоровье опустилось до 0. Игра окончена!')
            return zdorovie, x, y, True, False

    elif sob == 5:
        kluch(inventar)
        karta_komnat[y][x] = 0
        labirint[y][x] = 'i'

    elif sob == 6:
        # Портал телепортирует в случайную клетку поля
        labirint[y][x] = simvol_komnaty(karta_komnat[y][x])
        nov_x = randint(0, razmer - 1)
        nov_y = randint(0, razmer - 1)
        print(f'\nВспышка! ПОРТАЛ перенёс вас в случайную клетку (x={nov_x}, y={nov_y})!')
        x, y = nov_x, nov_y

        if karta_komnat[y][x] is None:
            karta_komnat[y][x] = choice(komnaty)
            nov_perviy = True
        else:
            nov_perviy = False

        labirint[y][x] = 'i'
        print('\nПоле после телепортации:')
        for stroka in labirint:
            print(' '.join(stroka))

        # Запускаем событие новой клетки (если не попали в другой портал подряд)
        nov_sob = karta_komnat[y][x]
        if nov_sob != 6:
            return obrabotat_komnatu(
                nov_sob, x, y, razmer, karta_komnat, labirint, inventar, zdorovie, nov_perviy
            )
        else:
            print('Вы попали прямо в другой портал — пространство снова закрутилось!')

    elif sob == 7:
        if zdorovie > 0:
            print(f'\nПОБЕДА! Вы нашли ВЫХОД из лабиринта с {zdorovie} HP!')
            poslednie = inventar[-2:] if len(inventar) >= 2 else inventar[:]
            print('Ваши трофеи на выходе (срез):', poslednie)
            return zdorovie, x, y, True, True
        else:
            print('\nУвы, ваше здоровье на нуле — дойти до выхода не удалось.')
            return zdorovie, x, y, True, False

    return zdorovie, x, y, False, False


# --- Инициализация поля и игрока ---
while True:
    razmer_str = input('Введите размер поля (например, 4 или 5): ').strip()
    if razmer_str.isdigit() and int(razmer_str) >= 2:
        razmer = int(razmer_str)
        break
    print('Введите целое число не меньше 2.')

labirint = [['*' for _ in range(razmer)] for _ in range(razmer)]
karta_komnat = [[None for _ in range(razmer)] for _ in range(razmer)]

inventar = []
zdorovie = 100
x = 0
y = 0

karta_komnat[y][x] = 0
labirint[y][x] = 'i'

print(
    '\nЛегенда: * - не исследовано, i - вы, . - пусто, С - сундук, '
    '! - монстр/ловушка, К - ключ, П - портал, В - выход, x - открытый сундук'
)
print('Стартовое поле:')
for stroka in labirint:
    print(' '.join(stroka))

# Типы комнат:
# 0 - пусто
# 1 - сундук с огнестрельным оружием
# 2 - сундук с амуницией
# 3 - сундук с оружием ближнего боя
# 4 - монстр / ловушка
# 5 - ключ
# 6 - портал (телепорт в случайную клетку)
# 7 - выход (победа при здоровье > 0)
komnaty = [0, 1, 2, 3, 4, 5, 6, 7]

while True:
    print(f'\nHP: {zdorovie} | Координаты: (x={x}, y={y})')
    b = input('Ход: вниз-вн, вверх-вв, влево-вл, вправо-вп, инвентарь-инв: ').strip().lower()

    if b == 'инв':
        upravlenie_inventarem(inventar)
        continue

    if b not in ('вн', 'вв', 'вл', 'вп'):
        print('Неизвестная команда. Попробуйте ещё раз.')
        continue

    if b == 'вн' and y >= razmer - 1:
        print('Вы не можете ходить вниз — там стена!')
        continue
    if b == 'вв' and y <= 0:
        print('Вы не можете ходить вверх — там стена!')
        continue
    if b == 'вл' and x <= 0:
        print('Вы не можете ходить влево — там стена!')
        continue
    if b == 'вп' and x >= razmer - 1:
        print('Вы не можете ходить вправо — там стена!')
        continue

    labirint[y][x] = simvol_komnaty(karta_komnat[y][x])

    if b == 'вн':
        y += 1
    elif b == 'вв':
        y -= 1
    elif b == 'вп':
        x += 1
    elif b == 'вл':
        x -= 1

    if karta_komnat[y][x] is None:
        karta_komnat[y][x] = choice(komnaty)
        perviy_vizit = True
    else:
        perviy_vizit = False

    labirint[y][x] = 'i'

    print('\nТекущее поле:')
    for stroka in labirint:
        print(' '.join(stroka))

    sob = karta_komnat[y][x]
    zdorovie, x, y, igra_okonchena, pobeda = obrabotat_komnatu(
        sob, x, y, razmer, karta_komnat, labirint, inventar, zdorovie, perviy_vizit
    )

    if igra_okonchena:
        break

    print('Инвентарь:', inventar if inventar else 'пуст')
   

        
    
    
   


        
        



 

