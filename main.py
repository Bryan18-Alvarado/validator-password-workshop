from password import Password


def main():
    password = Password(input("Ingresa tu contraseña: "))

    is_valid, errors = password.validate()

    if is_valid:
        print("La contraseña es válida.")
    else:
        print("La contraseña no es válida:")

        for error in errors:
            print(f"- {error}")


if __name__ == "__main__":
    main()
