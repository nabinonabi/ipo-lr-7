import json                                                    # импортируем модуль для работы с json
import os                                                      # импортируем модуль для работы с файловой системой
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8') # ипортируем библиотеки для восприятия русского языка

filename = "data.json"                                        # имя файла для хранения данных

operations_count = 0                                          # счетчик выполненных операций

if not os.path.exists(filename):                              # проверяем существует ли файл
    initial_data = [                                          # создаем начальные данные
        {"id": 1, "name": "Иван Иванов", "age": 25, "city": "Москва"},
        {"id": 2, "name": "Петр Петров", "age": 30, "city": "Минск"},
        {"id": 3, "name": "Мария Сидорова", "age": 22, "city": "Казань"},
        {"id": 4, "name": "Анна Ковалева", "age": 28, "city": "Могилёв"},
        {"id": 5, "name": "Сергей Смирнов", "age": 35, "city": "Брест"}
    ]
    with open(filename, 'w', encoding='utf-8') as file:       # открываем файл для записи
        json.dump(initial_data, file, ensure_ascii=False, indent=2)  # сохраняем начальные данные

while True:                                                   # основной цикл программы
    print("\n" + "="*40)                                      # выводим разделитель
    print("МЕНЮ")                                             # заголовок меню
    print("="*40)                                             # выводим разделитель
    print("1. Вывести все записи")                            # пункт меню 1
    print("2. Вывести запись по полю")                        # пункт меню 2
    print("3. Добавить запись")                               # пункт меню 3
    print("4. Удалить запись по полю")                        # пункт меню 4
    print("5. Выйти из программы")                            # пункт меню 5
    print("="*40)                                             # выводим разделитель
    
    choice = input("Выберите пункт меню (1-5): ")             # получаем выбор пользователя
    
    if choice == "1":                                         # если выбран пункт 1
        with open(filename, 'r', encoding='utf-8') as file:   # открываем файл для чтения
            data = json.load(file)                            # загружаем данные из файла
        
        print("\n" + "="*50)                                  # выводим разделитель
        print("ВСЕ ЗАПИСИ")                                   # заголовок
        print("="*50)                                         # выводим разделитель
        for i, record in enumerate(data, 1):                  # перебираем все записи
            print(f"Запись #{i}:")                            # номер записи
            for key, value in record.items():                 # перебираем поля записи
                print(f"  {key}: {value}")                    # выводим ключ и значение
            print("-" * 30)                                   # выводим разделитель
        operations_count += 1                                 # увеличиваем счетчик операций
    
    elif choice == "2":                                       # если выбран пункт 2
        try:                                                  # обработка исключений
            search_id = int(input("Введите ID для поиска: ")) # получаем ID для поиска
        except ValueError:                                    # если введено не число
            print("Ошибка: ID должен быть числом!")           # сообщение об ошибке
            continue                                          # возвращаемся к меню
            
        with open(filename, 'r', encoding='utf-8') as file:   # открываем файл для чтения
            data = json.load(file)                            # загружаем данные из файла
        
        found = False                                         # флаг найденной записи
        for i, record in enumerate(data):                     # перебираем записи
            if record.get("id") == search_id:                 # если найден нужный ID
                print(f"\nНайдена запись на позиции {i + 1}:") # выводим позицию записи
                print("="*30)                                 # выводим разделитель
                for key, value in record.items():             # перебираем поля записи
                    print(f"{key}: {value}")                  # выводим ключ и значение
                found = True                                  # устанавливаем флаг
                operations_count += 1                         # увеличиваем счетчик операций
                break                                         # прерываем цикл
        
        if not found:                                         # если запись не найдена
            print(f"\nЗапись с ID {search_id} не найдена!")   # сообщение об ошибке
    
    elif choice == "3":                                       # если выбран пункт 3
        with open(filename, 'r', encoding='utf-8') as file:   # открываем файл для чтения
            data = json.load(file)                            # загружаем данные из файла
        
        print("\nДобавление новой записи:")                   # заголовок
        new_id = int(input("Введите ID: "))                   # получаем новый ID
        new_name = input("Введите имя: ")                     # получаем имя
        new_age = int(input("Введите возраст: "))             # получаем возраст
        new_city = input("Введите город: ")                   # получаем город
        
        new_record = {                                        # создаем новую запись
            "id": new_id,                                     # добавляем ID
            "name": new_name,                                 # добавляем имя
            "age": new_age,                                   # добавляем возраст
            "city": new_city                                  # добавляем город
        }
        
        data.append(new_record)                               # добавляем запись в список
        
        with open(filename, 'w', encoding='utf-8') as file:   # открываем файл для записи
            json.dump(data, file, ensure_ascii=False, indent=2)  # сохраняем обновленные данные
        
        print("Запись успешно добавлена!")                    # сообщение об успехе
        operations_count += 1                                 # увеличиваем счетчик операций
    
    elif choice == "4":                                       # если выбран пункт 4
        try:                                                  # обработка исключений
            delete_id = int(input("Введите ID для удаления: "))  # получаем ID для удаления
        except ValueError:                                    # если введено не число
            print("Ошибка: ID должен быть числом!")           # сообщение об ошибке
            continue                                          # возвращаемся к меню
            
        with open(filename, 'r', encoding='utf-8') as file:   # открываем файл для чтения
            data = json.load(file)                            # загружаем данные из файла
        
        found = False                                         # флаг найденной записи
        for i, record in enumerate(data):                     # перебираем записи
            if record.get("id") == delete_id:                 # если найден нужный ID
                deleted_record = data.pop(i)                  # удаляем запись из списка
                with open(filename, 'w', encoding='utf-8') as file:  # открываем файл для записи
                    json.dump(data, file, ensure_ascii=False, indent=2)  # сохраняем обновленные данные
                print(f"\nЗапись с ID {delete_id} удалена:")  # сообщение об успехе
                for key, value in deleted_record.items():     # перебираем поля удаленной записи
                    print(f"{key}: {value}")                  # выводим ключ и значение
                found = True                                  # устанавливаем флаг
                operations_count += 1                         # увеличиваем счетчик операций
                break                                         # прерываем цикл
        
        if not found:                                         # если запись не найдена
            print(f"\nЗапись с ID {delete_id} не найдена!")   # сообщение об ошибке
    
    elif choice == "5":                                       # если выбран пункт 5
        print(f"\nПрограмма завершена.")                      # сообщение о завершении
        print(f"Количество выполненных операций: {operations_count}")  # выводим счетчик операций
        break                                                 # выходим из цикла
    
    else:                                                     # если введен неверный выбор
        print("Неверный выбор! Пожалуйста, выберите пункт от 1 до 5.")  # сообщение об ошибке