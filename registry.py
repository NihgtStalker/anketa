"""Журнал принятых и отклонённых анкет."""
from collections import Counter
from pathlib import Path
from people import AnketaError, parse_line


class Registry:
    def __init__(self):
        self.people = []
        self.errors = []

    def add(self, person):
        self.people.append(person)

    def add_error(self, nomer, text, reason):
        self.errors.append({"nomer": nomer, "text": text,
                            "reason": reason})

    def load(self, filename):
        try:
            with open(filename, encoding="utf-8") as file:
                lines = file.read().splitlines()
        except FileNotFoundError:
            return False
        self.people.clear()
        self.errors.clear()
        for nomer, line in enumerate(lines, 1):
            if not line.strip():
                continue
            try:
                self.add(parse_line(line))
            except AnketaError as error:
                self.add_error(nomer, line, str(error))
        return True

    def stats_roles(self):
        return dict(Counter(person.role() for person in self.people))

    def stats_groups(self):
        return dict(Counter(person.extra() for person in self.people
                            if person.role() == "студент"))

    def save_ok(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            for person in sorted(self.people):
                file.write(f"{person.fio};{person.mail};"
                           f"{person.phone};{person.extra()}\n")

    def save_errors(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            for error in self.errors:
                file.write(f'строка {error["nomer"]}: '
                           f'{error["reason"]}\n')
                file.write(f'{error["text"]}\n')

    def __len__(self):
        return len(self.people)

    def __iter__(self):
        return iter(self.people)
