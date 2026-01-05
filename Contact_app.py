Booklet = "Booklet.txt"


def booklet():
    file = open(Booklet, "r")
    lines = file.readlines()
    if len(lines) == 0:
        print("No Contact Found")
    else:
        print("\n" + "="*40)
        print("         CONTACT LIST")
        print("="*40)
        for line in reversed(lines):
            if line.strip():
                # Split name and rest
                name, details = line.strip().split(":", 1)
                # Parse the dictionary string to extract age and number
                details = details.replace("'", "").replace("{", "").replace("}", "")
                info_parts = details.split(",")

                print(f"\n📱 Name: {name}")
                for part in info_parts:
                    key_val = part.split(":")
                    print(f"   {key_val[0].strip().title()}: {key_val[1].strip()}")
                print("-"*40)
    file.close()


def clear_contact():
    file = open(Booklet, "w")
    file.close()
    print("Removed ALL Contact")


def save_contact(name, contact_info):
    file = open(Booklet, "a")
    file.write(name + ":" + str(contact_info) + "\n")
    file.close()


def contact_app():
    contacts = {}
    while True:
        print("1. Create Contact")
        print("2. View Contact")
        print("3. Delete Contact")
        print("4. Update Contact")
        print("5. Search Contact")
        print("6. Count Contact")
        print("7. Exit")
        choice = int(input("Enter your choice = "))

        if choice == 1:
            name = input("Enter Contact name = ")
            if name in contacts:
                print(f"Contact name {name} already in book")
            else:
                age = input("Enter Your Age = ")
                number = input("Enter your Number = ")
                contacts[name] = {'age': int(age), 'number': int(number)}
                print(f"Contact {name} has been created successfully")
                save_contact(name, contacts[name])
        elif choice == 2:
            for k, v in contacts.items():
                print(k, ":", v)
        elif choice == 3:
            name = input("Enter Contact Name to Delete = ")
            if name not in contacts:
                print("Contact Doesn't Exist")
            else:
                del contacts[name]
                print(f"Contact {name} has been Deleted Successfully")
        elif choice == 4:
            name = input("Enter Contact Name to be Updated = ")
            if name in contacts:
                age = input("Enter updated Age = ")
                number = input("Enter updated Number = ")
                contacts[name] = {'age': int(age), 'number': int(number)}
                save_contact(name, contacts[name])
                print(f"Contact {name} has been updated successfully")
            else:
                print(f"{name} Doesn't exist in Contact Book")
        elif choice == 5:
            search = input("Search Contact = ")
            found = False
            for name, contact in contacts.items():
                if search.lower() in name.lower():
                    print(f"Found - Name: {name}, Age: {contact['age']}, Mobile Number: {contact['number']}")
                    found = True
            if not found:
                print(f"No contact Found named {search}")
        elif choice == 6:
            print(f"Total contacts in your book: {len(contacts)}")
        elif choice == 7:
            print("Program Closed")
            break
        else:
            print("Invalid Input please select From (1 to 7)")


def main():
    print("\n-------------- Contact Book App ----------------")
    print("1. Menu")
    print("2. Contact List")
    print("3. Clear Data")
    choice = input("Enter Your choice = ")

    if choice == "1":
        contact_app()
    elif choice == "2":
        booklet()
    elif choice == "3":
        clear_contact()
    else:
        print("Enter a Valid choice")


if __name__ == "__main__":
    main()
