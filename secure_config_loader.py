import json

allowed_modes = {"development", "testing", "production"}

def validate_config(config):
    errors = []

    if "port" not in config:
        errors.append("Отсутствует параметр 'port'.")
    elif not isinstance(config["port"], int):
        errors.append("Параметр 'port' должен быть целым числом.")
    elif not (1 <= config["port"] <= 65535):
        errors.append("Порт должен находиться в диапазоне 1-65535.")

    if "timeout" not in config:
        errors.append("Отсутствует параметр 'timeout'.")
    elif not isinstance(config["timeout"], (int, float)):
        errors.append("Параметр 'timeout' должен быть числом.")
    elif config["timeout"] <= 0:
        errors.append("Таймаут должен быть больше 0.")

    if "mode" not in config:
        errors.append("Отсутствует параметр 'mode'.")
    elif not isinstance(config["mode"], str):
        errors.append("Параметр 'mode' должен быть строкой.")
    elif config["mode"] not in allowed_modes:
        errors.append(
            f"Недопустимый режим '{config['mode']}'. "
            f"Разрешено: {', '.join(allowed_modes)}."
        )

    return errors

def main():
    filename = input("Введите имя JSON-файла конфигурации: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            config = json.load(file)

    except FileNotFoundError:
        print("Ошибка: файл не найден.")
        return

    except json.JSONDecodeError as e:
        print(f"Ошибка JSON: {e}")
        return

    errors = validate_config(config)

    if errors:
        print("Конфигурация отклонена.")
        print("\nНайденные ошибки:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
    else:
        print("Конфигурация успешно прошла проверку.")
        print("Конфигурация безопасна:")
        print(json.dumps(config, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()