from datetime import datetime

dangerous_patterns = ["eval", "exec", "os.system", "__import__"]

dangerous_symbols = [";", "&", "|", "`", "$", "<", ">", "\n", "\r"]

log_file = "commands_history.log"

def contains_dangerous_pattern(command):
    command = command.lower()

    for pattern in dangerous_patterns:
        if pattern.lower() in command:
            return True

    return False


def sanitize_command(command):
    for symbol in dangerous_symbols:
        command = command.replace(symbol, "")

    return command.strip()


def save_command(command):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {command}\n")

def main():
    print("=== Input Sanitizer CLI ===")
    print("Введите 'exit' для выхода.\n")

    while True:
        command = input(">>> ").strip()

        if command.lower() == "exit":
            print("Работа завершена.")
            break

        if contains_dangerous_pattern(command):
            print("Команда отклонена: обнаружен опасный паттерн.")
            continue

        safe_command = sanitize_command(command)

        save_command(safe_command)

        print("Команда безопасна и сохранена.")
        print(f"Очищенная команда: {safe_command}")


if __name__ == "__main__":
    main()