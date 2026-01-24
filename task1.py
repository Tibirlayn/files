def get_cook_book(file_name: str):
    cook_book = {}

    with open(file_name, encoding='utf-8') as f:
        for line in f:
            name = line.strip()

            if not name:
                continue

            line_count = f.readline().strip()

            # тут проверяем пуст и является числом 
            if line_count and line_count.isdigit():
                count = int(line_count)
            else:
                break

            cook_book[name] = []

            for _ in range(count):
                ingredient_name, quantity, measure = f.readline().strip().split(" | ")

                cook_book[name].append({
                    'ingredient_name' : ingredient_name,
                    'quantity' : int(quantity),
                    'measure' : measure
                })


    return cook_book

if __name__ == "__main__":
    print(get_cook_book('book/recipes.txt'))
