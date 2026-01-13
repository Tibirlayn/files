import os

def get_file(file_path):
    name = os.path.basename(file_path)
    
    with open(file_path, encoding='utf-8') as f:
        lines = f.readlines()
        return [name, len(lines)] + [
            f'Строка номер {index} файла номер {name.split('.')[0]}'
            for index, line in enumerate(lines, 1)
        ]

def write_in_file(file1, file2):
    with open('sorted/final.txt', 'w', encoding='utf-8') as f:
        if len(file1) > len(file2):
            for text_data in [file2, file1]:
                for t in text_data:
                    f.write(str(t) + '\n')
        else:
            for text_data in [file1, file2]:
                for t in text_data:
                    f.write(str(t) + '\n')
                    

file1 = get_file('sorted/1.txt')
file2 = get_file('sorted/2.txt')

write_in_file(file1, file2)

