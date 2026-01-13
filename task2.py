from pprint import pprint

cook_book = {}

with open('book/recipes.txt', encoding='utf-8') as f:
    for line in f:
        name = line.strip()
        count = int(f.readline().strip())

        cook_book[name] = []

        for _ in range(count):
            ingredient_name, quantity, measure = f.readline().strip().split(" | ")

            cook_book[name].append({
                'ingredient_name' : ingredient_name,
                'quantity' : quantity,
                'measure' : measure
            })
        f.readline()

def get_shop_list_by_dishes(dishes, person_count):
    cook = {}
    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                qty = int(ingredient['quantity']) * person_count
                msr = ingredient['measure']

                if name not in cook:
                    cook[name] = {'measure':msr, 'quantity': qty}
                else:
                    cook[name]['quantity'] += qty
        else:
            print(f"Блюда '{dish}' нет в книге рецептов") 
        
    pprint(cook, sort_dicts=True, width=50)



get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)