import json

schema = {
    "id": int,
    "name": str,
    "email": str,
    "age": int
}

def validate_json(data):
    errors = []

    if not isinstance(data, dict):
        errors.append("Корневой элемент должен быть объектом (JSON Object).")
        return errors

    for field, expected_type in schema.items():
        if field not in data:
            errors.append(f"Отсутствует обязательное поле: '{field}'")
        elif not isinstance(data[field], expected_type):
            errors.append(
                f"Поле '{field}' имеет неверный тип. "
                f"Ожидается {expected_type.__name__}, "
                f"получено {type(data[field]).__name__}"
            )

    return errors

def main():
    filename = input("Введите имя JSON-файла: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        print("Ошибка: файл не найден.")
        return

    except json.JSONDecodeError as e:
        print(f"Ошибка JSON: {e}")
        return

    errors = validate_json(data)

    if not errors:
        print("JSON успешно прошел проверку.")
    else:
        print(f"Найдено ошибок: {len(errors)}")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")

if __name__ == "__main__":
    main()