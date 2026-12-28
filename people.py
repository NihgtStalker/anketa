"""Анкеты и проверка полей."""


class AnketaError(Exception):
    """Ошибка в данных анкеты."""


class Person:
    def __init__(self, fio, mail, phone):
        self.fio = self.normal_fio(fio)
        self.mail = self.normal_mail(mail)
        self.phone = self.normal_phone(phone)

    @staticmethod
    def normal_fio(value):
        words = value.split()
        if len(words) < 2:
            raise AnketaError("в ФИО меньше двух слов")
        if any(not part.isalpha()
               for word in words for part in word.split("-")):
            raise AnketaError("ФИО должно состоять из букв")
        return " ".join(words).title()

    @staticmethod
    def normal_mail(value):
        mail = value.strip().lower()
        if mail.count("@") != 1:
            raise AnketaError("в почте должен быть один знак @")
        name, domain = mail.split("@")
        if not name or "." not in domain:
            raise AnketaError("неверный адрес почты")
        if any(not part for part in domain.split(".")):
            raise AnketaError("неверный домен почты")
        return mail

    @staticmethod
    def normal_phone(value):
        if any(c not in "0123456789+()- " for c in value):
            raise AnketaError("в телефоне недопустимый символ")
        digits = "".join(c for c in value if c.isdigit())
        if len(digits) != 11 or digits[0] not in "78":
            raise AnketaError("телефон должен содержать 11 цифр")
        return (f"+7 ({digits[1:4]}) {digits[4:7]}-"
                f"{digits[7:9]}-{digits[9:11]}")

    def masked_phone(self):
        return f"+7 ({self.phone[4:7]}) ***-**-{self.phone[-2:]}"

    def short_fio(self):
        words = self.fio.split()
        return words[0] + " " + " ".join(w[0] + "." for w in words[1:])

    def role(self):
        return "?"

    def extra(self):
        return ""

    def __str__(self):
        return f"{self.fio} | {self.role()} | {self.extra()}"

    def __lt__(self, other):
        return self.fio.casefold() < other.fio.casefold()


class Student(Person):
    def __init__(self, fio, mail, phone, gruppa):
        super().__init__(fio, mail, phone)
        self.gruppa = gruppa.replace(" ", "").lower()
        if not self.gruppa:
            raise AnketaError("группа не указана")

    def role(self):
        return "студент"

    def extra(self):
        return self.gruppa


class Teacher(Person):
    def __init__(self, fio, mail, phone, kafedra):
        super().__init__(fio, mail, phone)
        self.kafedra = kafedra.strip()
        if not self.kafedra:
            raise AnketaError("кафедра не указана")

    def role(self):
        return "преподаватель"

    def extra(self):
        return self.kafedra


def parse_line(line):
    fields = [part.strip() for part in line.split(";")]
    if len(fields) != 5:
        raise AnketaError("ожидается пять полей")
    tip, fio, mail, phone, extra = fields
    if tip == "s":
        return Student(fio, mail, phone, extra)
    if tip == "t":
        return Teacher(fio, mail, phone, extra)
    raise AnketaError(f"неизвестный тип: {tip}")
