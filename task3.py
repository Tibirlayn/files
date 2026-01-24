import os

def read_file(file):
    with open(file, encoding='utf-8') as f:
        file_list = f.readlines()
    return [name.strip() for name in file_list]

def get_file(file_path):
    files_info = []
    for file_name in file_path:
        name = os.path.basename(file_name)
        
        with open(file_name, encoding='utf-8') as f:
            lines = f.readlines()
            files_info.append([name, len(lines), lines] )

    return sorted(files_info, key=lambda x: x[1])        


def write_in_file(files_info):
    with open('sorted/final.txt', 'w', encoding='utf-8') as f:
        for data in files_info:
            file_name, line_name, lines = data
            f.write(f"{file_name}\n{line_name}\n")
            f.writelines(lines)
            f.write("\n")
                    
file_list = read_file('sorted/files.txt') # собираем информацию по файлам
files_info = get_file(file_list) # формируем список 
result = write_in_file(files_info)

