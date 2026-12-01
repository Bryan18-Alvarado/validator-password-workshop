class Password:

    def __init__(self, password: str):
        self._password = password

    def _has_valid_length(self) -> bool:
        return len(self._password) > 8

    def _has_uppercase(self) -> bool:
        return any(char.isupper() for char in self._password)

    def _has_number(self) -> bool:
        return any(char.isdecimal() for char in self._password)

    def _has_repeated_characters(self) -> bool:
        for i in range(len(self._password) - 2):
            a, b, c = self._password[i:i + 3]

            if a == b == c:
                return True

        return False

    def _has_numeric_sequence(self) -> bool:
        for i in range(len(self._password) - 2):
            segment = self._password[i:i + 3]

            if segment.isdecimal():
                a, b, c = map(int, segment)

                if b - a == c - b == 1 or b - a == c - b == -1:
                    return True

        return False

    def validate(self) -> tuple[bool, list[str]]:
        errors = []

        if not self._has_valid_length():
            errors.append("La contraseña debe de tener más de 8 caracteres")

        if not self._has_uppercase():
            errors.append("La contraseña debe de tener al menos una mayuscula")

        if not self._has_number():
            errors.append("La contraseña debe de tener al menos un numero")

        if self._has_repeated_characters():
            errors.append(
                "La contraseña no debe de tener caracteres repetidos consecutivamente")

        if self._has_numeric_sequence():
            errors.append(
                "La contraseña no debe de tener numeros repetidos consecutivamente")

        return not errors, errors
