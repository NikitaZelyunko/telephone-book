from pathlib import Path

import os


def clear_console():
    command = "cls" if os.name == "nt" else "clear"
    os.system(command)


def create_work_dir(workDirPath):
    Path(workDirPath).mkdir(parents=True, exist_ok=True)


def file_is_exists(path_to_file):
    my_file = Path(path_to_file)
    return my_file.is_file()


WORK_DIR_PATH = "dist"


def get_phone_book_dir_path(phone_book_name):
    return f"{WORK_DIR_PATH}/{phone_book_name}"


def phone_book_is_exists(phone_book_name):
    return file_is_exists(f"{get_phone_book_dir_path(phone_book_name)}/book.txt")


def print_menu(items):
    for index, item in enumerate(items, 1):
        print(f"{index}. {item}")


def create_phone_book_file(phone_book_name):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    create_work_dir(phone_book_dir_path)
    phone_file = open(f"{phone_book_dir_path}/book.txt", "w", encoding="UTF-8")
    phone_file.close()

    phone_book_info_file = open(
        f"{phone_book_dir_path}/book-info.txt", "w", encoding="UTF-8"
    )
    current_id = 0
    phone_book_info_file.write(f"{current_id}")
    phone_book_info_file.close()


def get_contact_file_str(contact):
    return f"{contact['id']}|{contact['name']}|{contact['phone']}|{contact['description']}\n"


def add_new_contact(phone_book_name, contact):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)

    phone_book_info_file = open(
        f"{phone_book_dir_path}/book-info.txt", "r", encoding="UTF-8"
    )
    current_id = phone_book_info_file.readline().strip()
    phone_book_info_file.close()

    new_contact_id = 1
    if current_id.isdigit():
        new_contact_id = int(current_id) + 1

    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "a", encoding="UTF-8")
    contact["id"] = new_contact_id
    phone_book_file.write(get_contact_file_str(contact))
    phone_book_file.close()

    phone_book_info_file = open(
        f"{phone_book_dir_path}/book-info.txt", "w", encoding="UTF-8"
    )
    phone_book_info_file.write(f"{new_contact_id}")
    phone_book_info_file.close()

    return new_contact_id


def display_create_contact_form(existed_contact=None):
    contact_name = ""
    while True:
        existed_contact_name = f"{existed_contact['name']}" if existed_contact else ""
        default_contact_name_str = (
            f"[{existed_contact_name}]" if existed_contact_name else ""
        )
        contact_name = input(f"Input Name*:{default_contact_name_str}")
        if not contact_name:
            if existed_contact_name:
                contact_name = existed_contact_name
            else:
                print("You must input not empty name")
                continue
        break

    contact_phone = ""
    while True:
        existed_contact_phone = f"{existed_contact['phone']}" if existed_contact else ""
        default_contact_phone_str = (
            f"[{existed_contact_phone}]" if existed_contact_phone else ""
        )
        contact_phone = input(f"Input Phone*:{default_contact_phone_str}")
        if not contact_phone:
            if existed_contact_phone:
                contact_phone = existed_contact_phone
            else:
                print("You must input not empty phone")
                continue
        break
    existed_contact_description = (
        f"{existed_contact['description']}" if existed_contact else ""
    )
    default_contact_description_str = (
        f"[{existed_contact_description}]" if existed_contact_description else ""
    )
    contact_description = input(f"Input Description:{default_contact_description_str}")
    if not contact_description:
        if existed_contact_description:
            contact_description = existed_contact_description

    return {
        "name": contact_name,
        "phone": contact_phone,
        "description": contact_description,
    }


def display_contact(contact):
    print(
        f"ID: {contact['id']}\nName: {contact['name']}\nPhone: {contact['phone']}\nDescription: {contact['description']}"
    )


def display_add_new_contact_form(phone_book_name):
    clear_console()
    print("Add new contact")
    new_contact = display_create_contact_form()

    new_contact_id = add_new_contact(phone_book_name, new_contact)
    new_contact["id"] = new_contact_id
    clear_console()
    print("Added contact")
    display_contact(new_contact)


def get_contact_from_file_line_str(contact_str: str):
    [contact_id, contact_name, contact_phone, contact_description] = contact_str.split(
        "|"
    )
    return {
        "id": contact_id,
        "name": contact_name,
        "phone": contact_phone,
        "description": contact_description[:-1],
    }


def find_single_contact(phone_book_name, search_str):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "r", encoding="UTF-8")
    normalized_search_str = search_str.lower()
    for file_line in phone_book_file:
        contact = get_contact_from_file_line_str(file_line)
        if (
            normalized_search_str in contact["id"].lower()
            or normalized_search_str in contact["name"].lower()
            or normalized_search_str in contact["phone"].lower()
            or normalized_search_str in contact["description"].lower()
        ):
            phone_book_file.close()
            return contact


def find_contact_by_id(phone_book_name, search_contact_id):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "r", encoding="UTF-8")
    for file_line in phone_book_file:
        contact = get_contact_from_file_line_str(file_line)
        if search_contact_id == contact["id"].lower():
            phone_book_file.close()
            return contact


def display_find_contact_form(phone_book_name):
    clear_console()
    print("Find contact")

    search_str = ""
    while True:
        search_str = input("Input search string*:")
        if search_str == "":
            print("You must input not empty search string")
            continue
        break

    find_result = find_single_contact(phone_book_name, search_str)
    if find_result is None:
        print("Contact not found")
    else:
        display_contact(find_result)


def replace_contact(phone_book_name, old_contact, new_contact):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "r", encoding="UTF-8")

    temp_book_file = open(f"{phone_book_dir_path}/temp-book.txt", "w", encoding="UTF-8")
    replace_contact_id = old_contact["id"]
    for contact_str in phone_book_file:
        if contact_str.startswith(replace_contact_id):
            new_contact["id"] = replace_contact_id
            temp_book_file.write(get_contact_file_str(new_contact))
        else:
            temp_book_file.write(contact_str)
    phone_book_file.close()
    temp_book_file.close()

    os.remove(f"{phone_book_dir_path}/book.txt")
    os.rename(f"{phone_book_dir_path}/temp-book.txt", f"{phone_book_dir_path}/book.txt")
    return new_contact


def edit_contact_form(phone_book_name, contact):
    print("Edit contact")
    new_contact = display_create_contact_form(contact)
    return replace_contact(phone_book_name, contact, new_contact)


def delete_contact(phone_book_name, delete_contact_id):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "r", encoding="UTF-8")

    temp_book_file = open(f"{phone_book_dir_path}/temp-book.txt", "w", encoding="UTF-8")
    for contact_str in phone_book_file:
        if contact_str.startswith(delete_contact_id):
            continue
        else:
            temp_book_file.write(contact_str)
    phone_book_file.close()
    temp_book_file.close()

    os.remove(f"{phone_book_dir_path}/book.txt")
    os.rename(f"{phone_book_dir_path}/temp-book.txt", f"{phone_book_dir_path}/book.txt")


def delete_contact_form(phone_book_name, contact):
    clear_console()
    print("Delete contact")
    display_contact(contact)
    delete_accept = input("Are you sure for deleting? [Yes/No]:")
    if delete_accept == "No" or delete_accept.lower() != "yes":
        return
    delete_contact(phone_book_name, contact["id"])
    print("Successfully deleted")


MANAGE_CONTACT_MENU_ITEMS = ["Edit", "Delete", "Back"]


def display_manage_contact_form(phone_book_name, contact):
    command_not_found = False
    current_contact = contact
    while True:
        if command_not_found:
            print("Command not found")
            command_not_found = False
        print("Working with contact:")
        display_contact(current_contact)
        print("Please select option:")
        print_menu(MANAGE_CONTACT_MENU_ITEMS)
        command = input(":")
        if str.isdigit(command):
            command = int(command)
            if command == 1:
                new_contact = edit_contact_form(phone_book_name, current_contact)
                current_contact = new_contact
                clear_console()
                continue
            if command == 2:
                delete_contact_form(phone_book_name, current_contact)
                return
            if command == 3:
                clear_console()
                return
        command_not_found = True
        clear_console()


def display_select_contact_form(phone_book_name):
    contact_id = ""

    contact_id = input("Input contact id*:")
    if contact_id == "":
        print("Contact id cannot be empty")
        return

    contact = find_contact_by_id(phone_book_name, contact_id)
    if not contact:
        print(f"Contact with id: {contact_id} not found")
        return

    clear_console()
    display_manage_contact_form(phone_book_name, contact)


def display_show_all_form(phone_book_name):
    phone_book_dir_path = get_phone_book_dir_path(phone_book_name)
    phone_book_file = open(f"{phone_book_dir_path}/book.txt", "r", encoding="UTF-8")

    print("---------------------------------------------------")
    for contact_str in phone_book_file:
        display_contact(get_contact_from_file_line_str(contact_str))
        print("---------------------------------------------------")
    phone_book_file.close()


BOOK_MENU_ITEMS = ["Add new contact", "Find", "Manage contact", "Show all", "Back"]


def display_book_window(phone_book_name):
    command_not_found = False
    while True:
        if command_not_found:
            print("Command not found")
            command_not_found = False
        print(f'Working with phone book "{phone_book_name}":')
        print("Please select option:")
        print_menu(BOOK_MENU_ITEMS)
        command = input(":")
        if str.isdigit(command):
            command = int(command)
            if command == 1:
                display_add_new_contact_form(phone_book_name)
                continue
            if command == 2:
                display_find_contact_form(phone_book_name)
                continue
            if command == 3:
                display_select_contact_form(phone_book_name)
                continue
            if command == 4:
                display_show_all_form(phone_book_name)
                return
            if command == 5:
                clear_console()
                return
        command_not_found = True
        clear_console()


def display_create_book_form(file_name=None):
    if not file_name:
        file_name = input("Input new book file name:")

    if not file_name:
        clear_console()
        print("file name cannot be empty")
        return

    if phone_book_is_exists(file_name):
        overwrite_answer = input(
            "Telephone book is exists. Are you sure you want to overwrite? [Yes/No]"
        )
        if overwrite_answer == "No" or overwrite_answer.lower() != "yes":
            return

    create_phone_book_file(file_name)
    clear_console()
    display_book_window(file_name)


def display_open_book_form():
    file_name = input("Input book file name:")
    if not file_name:
        clear_console()
        print("file name cannot be empty")
        return

    if not phone_book_is_exists(file_name):
        overwrite_answer = input(
            "Telephone book not exists. Are you want create it? [Yes/No]"
        )
        if overwrite_answer == "No" or overwrite_answer.lower() != "yes":
            return
        clear_console()
        display_create_book_form(file_name)
        return
    clear_console()
    display_book_window(file_name)


ROOT_MENU_ITEMS = ["Open book", "Create new", "Exit"]


def display_root_window():
    clear_console()
    command_not_found = False
    while True:
        if command_not_found:
            print("Command not found")
            command_not_found = False

        print("Welcome to telephone book")
        print("Please select option:")
        print_menu(ROOT_MENU_ITEMS)
        command = input(":")
        if str.isdigit(command):
            command = int(command)
            if command == 1:
                clear_console()
                display_open_book_form()
                continue
            if command == 2:
                clear_console()
                display_create_book_form()
                continue
            if command == 3:
                return
        elif command == "exit":
            return
        command_not_found = True
        clear_console()


def init():
    display_root_window()


init()
