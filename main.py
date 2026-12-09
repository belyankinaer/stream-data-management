from reader import FileReader

filename = "data.txt"

line_iterator = FileReader(filename)
line_number = 1

while True:
    try:
        line = next(line_iterator)
        print(f"Строка {line_number}: {line}")
        line_number += 1

    except StopIteration:
        print("Файл прочитан полностью")
        break
