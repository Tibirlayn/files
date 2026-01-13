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
    
print(cook_book)

