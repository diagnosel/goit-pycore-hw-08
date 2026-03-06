from storage import save_data, load_data
from handlers import (
    parse_input,
    add_contact,
    change_contact,
    show_phone,
    add_birthday,
    show_birthday,
    birthdays,
)


def main():
    book = load_data()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()

        if not user_input:
            continue

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        elif command == "all":
            if not book.data:
                print("Address book is empty.")
            else:
                for record in book.data.values():
                    print(record)

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
