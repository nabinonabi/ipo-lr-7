#Маргарита
import json                                                  # импортируем модуль для работы с json
import sys                                                   # импортируем модуль системных функций
import io                                                    # импортируем модуль для работы с вводом-выводом

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')  # настраиваем кодировку вывода в utf-8

with open('dump.json', 'r', encoding='utf-8') as file:       # открываем файл dump.json для чтения
    data = json.load(file)                                   # загружаем данные из файла в переменную data

code = input("Введите номер квалификации: ").strip()         # запрашиваем у пользователя код и удаляем пробелы

found = None                                                 # создаем переменную для хранения найденного результата
for item in data:                                            # перебираем все элементы в данных
    if item.get('model') == 'data.skill' and item['fields']['code'] == code:  # проверяем модель и код
        skill = item['fields']                               # сохраняем поля квалификации
        
        for spec in data:                                    # ищем соответствующую специальность
            if spec.get('model') == 'data.specialty' and spec['pk'] == skill['specialty']:  # проверяем модель и ключ
                found = {                                    # создаем словарь с найденными данными
                    'skill_code': code,                      # код квалификации
                    'skill_title': skill['title'],           # название квалификации
                    'spec_code': spec['fields']['code'],     # код специальности
                    'spec_title': spec['fields']['title'],   # название специальности
                    'c_type': spec['fields']['c_type']       # тип специальности
                }
                break                                        # прерываем поиск специальности
        break                                                # прерываем поиск квалификации

if found:                                                    # если что-то найдено
    print("=============== Найдено ===============")        # выводим заголовок
    print(f"{found['spec_code']} >> Специальность \"{found['spec_title']}\", {found['c_type']}")  # выводим данные спец
    print(f"{found['skill_code']} >> Квалификация \"{found['skill_title']}\"")  # выводим данные квалификации
else:                                                        # если ничего не найдено
    print("=============== Не найдено ===============")     # выводим сообщение об отсутствии результатов