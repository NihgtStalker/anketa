"""Чтение анкет, вывод таблицы и запись результатов."""
import sys
from registry import Registry


def print_table(zhurnal):
    print(f'{"№":>3}  {"ФИО":<29} {"Роль":<14} '
          f'{"Группа/кафедра":<18} Телефон')
    print("-" * 87)
    for i, person in enumerate(sorted(zhurnal), 1):
        print(f"{i:>3}  {person.fio:<29} {person.role():<14} "
              f"{person.extra():<18} {person.masked_phone()}")
    print("-" * 87)


def print_errors(zhurnal):
    print(f"Отклонено строк: {len(zhurnal.errors)}")
    for error in zhurnal.errors:
        print(f'  строка {error["nomer"]}: {error["reason"]}')
        print(f'      {error["text"]}')


def print_stats(zhurnal):
    print(f"Принято: {len(zhurnal)} | Отклонено: {len(zhurnal.errors)}")
    for title, stat in (("По ролям", zhurnal.stats_roles()),
                        ("По группам", zhurnal.stats_groups())):
        print(f"\n{title}:")
        for name, count in sorted(stat.items()):
            print(f"  {name:<16} {count}")


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "anketa.txt"
    zhurnal = Registry()
    if not zhurnal.load(filename):
        print(f"Файл {filename} не найден. Работа завершена.")
        return
    print_table(zhurnal)
    print_errors(zhurnal)
    print_stats(zhurnal)
    zhurnal.save_ok("ok.txt")
    zhurnal.save_errors("errors.txt")
    print("\nСохранены ok.txt и errors.txt")


if __name__ == "__main__":
    main()
