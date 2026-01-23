def get_cook_book(file_name: str):
    cook_book = {}

    with open(file_name, encoding='utf-8') as f:
        for line in f:
            name = line.strip()
            count = int(f.readline().strip())

            cook_book[name] = []

            for _ in range(count):
                ingredient_name, quantity, measure = f.readline().strip().split(" | ")

                cook_book[name].append({
                    'ingredient_name' : ingredient_name,
                    'quantity' : int(quantity),
                    'measure' : measure
                })
            f.readline()

    return cook_book

if __name__ == "__main__":
    print(get_cook_book('book/recipes.txt'))