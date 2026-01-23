from pprint import pprint
from task1 import get_cook_book

cook_book = get_cook_book('book/recipes.txt')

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