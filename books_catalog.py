# функция: удалить книгу из каталога
def remove_book(books_catalog):
    view_all_books(books_catalog)
    try:
        book_number = int(input("Введите номер книги для удаления: "))
        if 1 <= book_number <= len(books_catalog):
            removed = books_catalog.pop(book_number - 1)
            save_data(BOOKS_FILE, books_catalog)
            print(f'Книга "{removed["name"]}" удалена из каталога.')
        else:
            print('Ошибка: книги с таким номером нет.')
    except ValueError:
        print("Ошибка: нужно вводить число!")

# функция: удалить книгу из избранного
def remove_favorite(favorites_list):
    view_favorites(favorites_list)
    try:
        book_number = int(input("Введите номер книги для удаления из избранного: "))
        if 1 <= book_number <= len(favorites_list):
            removed = favorites_list.pop(book_number - 1)
            save_data(FAVORITES_FILE, favorites_list)
            print(f'Книга "{removed["name"]}" удалена из избранного.')
        else:
            print('Ошибка: книги с таким номером нет в избранном.')
    except ValueError:
        print("Ошибка: нужно вводить число!")

import json
import os

BOOKS_FILE = 'books_catalog.json'
FAVORITES_FILE = 'favorites.json'

def load_data(filename, default):
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    return default

def save_data(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

books_catalog = load_data(BOOKS_FILE, [
    {'name': 'A Byte of Python', 'category': 'Научная'},
    {'name': '1984', 'category': 'Антиутопия'},
    {'name': 'Грокаем алгоритмы', 'category': 'Научная'},
    {'name': 'Государство', 'category': 'Философия'},
    {'name': 'Совершенный код', 'category': 'Научная'}
])
favorites = load_data(FAVORITES_FILE, [])


# функция: показать все книги 
def view_all_books(books_catalog):
    print("\nMoi books_catalog:")
    if not books_catalog:  
        print("список пуст")
    else:
        for i, book in enumerate(books_catalog, start=1):
            print(f'{i}. "{book["name"]}" ({book["category"]})')

# функция: добавить книгу
def add_new_book(books_catalog):
    name = input("Введите название книги: ")
    category = input("Введите категорию книги: ")
    new_book = {"name": name, "category": category}
    books_catalog.append(new_book)
    save_data(BOOKS_FILE, books_catalog)
    print(f'Книга "{name}" добавлена!')

# функция: добавить в избранные


def add_to_favorites_by_input(books_catalog, favorites_list):
    view_all_books(books_catalog)  
    try:
        book_number = int(input("\nВведите номер книги, которую хотите добавить в избранное: "))
        add_to_favorites(books_catalog, book_number, favorites_list)
    except ValueError:
        print("Ошибка: нужно вводить число!")

def add_to_favorites(books_catalog, book_number, favorites_list):
    if 1 <= book_number <= len(books_catalog):
        book = books_catalog[book_number - 1]
        if book in favorites_list:
            print(f'Книга "{book["name"]}" уже в избранном.')
        else:
            favorites_list.append(book)
            save_data(FAVORITES_FILE, favorites_list)
            print(f'Книга "{book["name"]}" добавлена в избранное.')
    else:
        print('Ошибка: книги с таким номером нет.')
    
# функция: показать список избранных
def view_favorites(favorites_list):
    if not favorites_list:
        print('Список избранного пуст.')
    else:
        print('Избранные книги:')
        for book in favorites_list:
            print(f'"{book["name"]}" ({book["category"]})')

            




if __name__ == "__main__":
    while True:
        print("\nМеню:")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Добавить книгу в избранное")
        print("4. Показать избранные книги")
        print("5. Удалить книгу из каталога")
        print("6. Удалить книгу из избранного")
        print("0. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            view_all_books(books_catalog)
        elif choice == "2":
            add_new_book(books_catalog)
        elif choice == "3":
            add_to_favorites_by_input(books_catalog, favorites)
        elif choice == "4":
            view_favorites(favorites)
        elif choice == "5":
            remove_book(books_catalog)
        elif choice == "6":
            remove_favorite(favorites)
        elif choice == "0":
            break
        else:
            print("Некорректный выбор!")


