import subprocess

allowed_commands = ["ls", "pwd", "date", "whoami"]


def execute_command():
    command = input("Введите команду: ").strip()

    if command not in allowed_commands:
        print("Ошибка: команда не разрешена.")
        return

    try:
        result = subprocess.run(
            [command],
            capture_output=True,
            text=True
        )

        print(result.stdout if result.stdout else "(нет вывода)")

        if result.stderr:
            print("\n=== Ошибка ===")
            print(result.stderr)

        print(f"\nКод завершения: {result.returncode}")

    except Exception as e:
        print(f"Ошибка выполнения: {e}")


if __name__ == "__main__":
    execute_command()