import os

allowed_extension = {".txt", ".log", ".md"}

secure_dir = "./secure_uploads"

def sanitize_filename(filename):
    filename = filename.replace("/", "")
    filename = filename.replace("\\", "")
    filename = filename.replace("..", "")
    filename = filename.replace("~", "")
    return filename


def main():
    filename = input("Введите имя файла: ").strip()

    safe_name = sanitize_filename(filename)

    _, extension = os.path.splitext(safe_name)

    if extension.lower() not in allowed_extension:
        print("Ошибка: недопустимое расширение файла.")
        return

    os.makedirs(secure_dir, exist_ok=True)

    safe_path = os.path.join(secure_dir, safe_name)

    with open(safe_path, "w", encoding="utf-8") as file:
        file.write("")

    print(f"Файл успешно сохранён: {safe_path}")


if __name__ == "__main__":
    main()