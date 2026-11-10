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


def show_matrix():
    global matrix
    if matrix is None:
        print("\nМассив еще не создан!")
        return
    print("\nВаш массив:")
    for row in matrix:
        print(row)


def main():
    while True:
        print_main_menu()
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            input_size()
        elif choice == "2":
            print("\nФункционал создания массива находится в разработке.")
        elif choice == "3":
            show_matrix()
        elif choice == "4":
            print("\nФункционал выполнения функций находится в разработке.")
        elif choice == "5":
            print("\nВыход из программы.")
            break
        else:
            print("\nНекорректный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
