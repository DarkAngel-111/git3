def read_cook_book(filename):
    cook_book = {}

    with open(filename, 'r', encoding='utf-8') as file:
        current_dish = None

        for line in file:
            line = line.strip()

            if not line or line.isdigit() or line.startswith(('#', '**')):
                continue

            if '|' not in line and line[0].isalpha():
                current_dish = line
                cook_book[current_dish] = []
            elif '|' in line and current_dish:
                name, qty, measure = map(str.strip, line.split('|'))

                cook_book[current_dish].append({
                    'ingredient_name': name,
                    'quantity': int(qty),
                    'measure': measure
                })

    return cook_book

cook_book = read_cook_book("text.txt")

def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']

                # Если ингредиент уже есть в списке, складываем количества
                if name in shop_list:
                    shop_list[name]['quantity'] += quantity
                else:
                    shop_list[name] = {
                        'measure': measure,
                        'quantity': quantity
                    }

    return shop_list


# Пример использования
result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)

print(result)

