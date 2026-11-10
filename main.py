import random
import sys

rows = 0
cols = 0
matrix = None


def print_main_menu():
    print("\nГлавное меню:")
    print("1. Ввод размера массива")
    print("2. Создание массива")
    print("3. Просмотр массива")
    print("4. Выполнение функций")
    print("5. Выход")


def input_size():
    global rows, cols, matrix
    print("\nВведите размер массива")
    try:
        r = int(input("Количество строк: "))
        c = int(input("Количество столбцов: "))
        if r <= 0 or c <= 0:
            print("Ошибка: размеры должны быть положительными числами.")
            return
        rows = r
        cols = c
        matrix = None
        print(f"Размер установлен: {rows} строк, {cols} столбцов.")
    except ValueError:
        print("Ошибка: введите корректные целые числа.")


def create_array():
    global rows, cols, matrix
    if rows <= 0 or cols <= 0:
        print("\nСначала задайте размер массива (пункт 1)!")
        return

    while True:
        print("\nСоздание массива:")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            new_matrix = []
            print(f"Введите элементы матрицы ({rows}x{cols}):")
            try:
                for i in range(rows):
                    row = []
                    for j in range(cols):
                        val = int(input(f"Элемент [{i}][{j}]: "))
                        row.append(val)
                    new_matrix.append(row)
                matrix = new_matrix
                print("Массив создан")
                break
            except ValueError:
                print("Ошибка: введено не целое число. Заполнение прервано.")
        elif choice == "2":
            matrix = [[random.randint(0, 100) for _ in range(cols)] for _ in range(rows)]
            print("Массив создан (заполнен случайными числами от 0 до 100)")
            break
        elif choice == "3":
            break
        else:
            print("Некорректный выбор. Попробуйте снова.")


def show_matrix():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nВаш массив:")
    for row in matrix:
        print(row)


def func_3_negative_indices():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nФункция 3: Индексы отрицательных элементов")
    found = False
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] < 0:
                print(f"Отрицательный элемент {matrix[i][j]} находится в строке {i}, столбце {j}")
                found = True
    if not found:
        print("В массиве нет отрицательных элементов.")


def func_5_multiples_of_5():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nФункция 5: Элементы, кратные 5, и их индексы")
    found = False
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] % 5 == 0:
                print(f"Элемент {matrix[i][j]} кратен 5: строка {i}, столбец {j}")
                found = True
    if not found:
        print("Элементов, кратных 5, не найдено.")


def func_6_sums_rows_cols():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nФункция 6: Суммы строк и столбцов")
    print("Суммы строк:")
    for i in range(len(matrix)):
        row_sum = sum(matrix[i])
        print(f"Строка {i}: {row_sum}")

    print("Суммы столбцов:")
    for j in range(len(matrix[0])):
        col_sum = sum(matrix[i][j] for i in range(len(matrix)))
        print(f"Столбец {j}: {col_sum}")


def func_22_even_sum():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nФункция 22: Сумма четных элементов массива")
    even_sum = 0
    even_count = 0
    for row in matrix:
        for val in row:
            if val % 2 == 0:
                even_sum += val
                even_count += 1
    print(f"Количество четных элементов: {even_count}")
    print(f"Сумма четных элементов: {even_sum}")


def func_15_subtract_last_row():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    if len(matrix) < 2:
        print("\nДля выполнения функции требуется как минимум 2 строки!")
        return
    print("\nФункция 15: Поэлементное вычитание последней строки из всех строк, кроме последней")
    last_row = matrix[-1]
    print(f"Последняя строка (вычитаемое): {last_row}")
    for i in range(len(matrix) - 1):
        for j in range(len(matrix[0])):
            matrix[i][j] -= last_row[j]
    print("Результат операции (обновленный массив):")
    for row in matrix:
        print(row)


def execute_functions():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан! Сначала создайте массив.")
        return

    while True:
        print("\nВыполнение функций")
        print("1. Функция 3: Индексы отрицательных элементов")
        print("2. Функция 5: Элементы, кратные 5")
        print("3. Функция 6: Суммы строк и столбцов")
        print("4. Функция 22: Сумма четных элементов")
        print("5. Функция 15: Вычитание последней строки")
        print("0. Назад")
        choice = input("Выберите функцию: ").strip()

        if choice == "1":
            func_3_negative_indices()
        elif choice == "2":
            func_5_multiples_of_5()
        elif choice == "3":
            func_6_sums_rows_cols()
        elif choice == "4":
            func_22_even_sum()
        elif choice == "5":
            func_15_subtract_last_row()
        elif choice == "0":
            break
        else:
            print("Некорректный выбор. Попробуйте снова.")


def main():
    while True:
        print_main_menu()
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            input_size()
        elif choice == "2":
            create_array()
        elif choice == "3":
            show_matrix()
        elif choice == "4":
            execute_functions()
        elif choice == "5":
            print("\nВыход из программы.")
            break
        else:
            print("\nНекорректный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
