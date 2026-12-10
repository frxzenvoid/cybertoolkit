
import os
import platform
import socket
import secrets
import string


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print("""
╔══════════════════════════════════════╗
║          PYTHON CYBER TOOLKIT        ║
║          Educational Edition         ║
╚══════════════════════════════════════╝
""")


def system_information():
    clear_screen()
    banner()

    print("System Information")
    print("-" * 35)
    print(f"Operating System : {platform.system()}")
    print(f"Version          : {platform.release()}")
    print(f"Machine          : {platform.machine()}")
    print(f"Processor        : {platform.processor()}")

    input("\nPress ENTER to continue...")


def ip_information():
    clear_screen()
    banner()

    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)

        print("Network Information")
        print("-" * 35)
        print(f"Hostname : {hostname}")
        print(f"Local IP : {ip}")

    except Exception as error:
        print(f"An error occurred: {error}")

    input("\nPress ENTER to continue...")


def generate_password():
    clear_screen()
    banner()

    try:
        length = int(input("Password length: "))

        if length < 4:
            print("\nPassword length must be at least 4 characters.")
            input("\nPress ENTER to continue...")
            return

        characters = string.ascii_letters + string.digits + "!@#$%^&*"

        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        print("\nGenerated Password:")
        print("=" * 35)
        print(password)
        print("=" * 35)

    except ValueError:
        print("\nPlease enter a valid number.")

    input("\nPress ENTER to continue...")


def calculator():
    clear_screen()
    banner()

    try:
        number1 = float(input("First number: "))
        operator = input("Operation (+ - * /): ")
        number2 = float(input("Second number: "))

        if operator == "+":
            result = number1 + number2

        elif operator == "-":
            result = number1 - number2

        elif operator == "*":
            result = number1 * number2

        elif operator == "/":
            if number2 == 0:
                print("\nCannot divide by zero.")
                input("\nPress ENTER to continue...")
                return

            result = number1 / number2

        else:
            print("\nInvalid operation.")
            input("\nPress ENTER to continue...")
            return

        print(f"\nResult: {result}")

    except ValueError:
        print("\nInvalid number.")

    input("\nPress ENTER to continue...")


def menu():
    while True:
        clear_screen()
        banner()

        print("""
[1] System Information
[2] Network Information
[3] Secure Password Generator
[4] Calculator
[5] Exit
""")

        choice = input("Select an option > ")

        if choice == "1":
            system_information()

        elif choice == "2":
            ip_information()

        elif choice == "3":
            generate_password()

        elif choice == "4":
            calculator()

        elif choice == "5":
            clear_screen()
            print("Goodbye!")
            break

        else:
            print("\nInvalid selection.")
            input("Press ENTER to continue...")


menu()