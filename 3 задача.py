import os


def merge_files(file_list, output_filename='result.txt'):
    """
    Объединяет файлы в один, сортируя по количеству строк

    Args:
        file_list: список имен файлов для объединения
        output_filename: имя результирующего файла
    """

    # Собираем информацию о файлах: имя, количество строк, содержимое
    files_data = []

    for filename in file_list:
        # Проверяем существование файла
        if not os.path.exists(filename):
            print(f"Предупреждение: файл {filename} не найден, пропускаем")
            continue

        # Читаем файл и считаем строки
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            files_data.append({
                'name': filename,
                'line_count': len(lines),
                'content': lines
            })

    # Сортируем файлы по количеству строк (от меньшего к большему)
    files_data.sort(key=lambda x: x['line_count'])

    # Записываем результат в выходной файл
    with open(output_filename, 'w', encoding='utf-8') as output_file:
        for file_data in files_data:
            # Записываем служебную информацию
            output_file.write(f"\n{file_data['name']}\n")
            output_file.write(f"{file_data['line_count']}\n")

            # Записываем содержимое файла
            for line in file_data['content']:
                output_file.write(line)

    print(f"Файлы успешно объединены в {output_filename}")


# Пример использования
if __name__ == "__main__":
    # Список файлов для объединения
    files_to_merge = ['1.txt', '2.txt', '3.txt']

    # Объединяем файлы
    merge_files(files_to_merge)