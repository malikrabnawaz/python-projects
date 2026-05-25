contacts = []

def add_contact(name, email, phone, tags):
    contact = {
        "name":  name,
        "email": email,
        "phone": phone,
        "tags":  tags,
    }
    contacts.append(contact)

def remove_contact(name):
    global contacts
    contacts = [c for c in contacts if c["name"].lower() != name.lower()]

def search_by_name(query):
    return [c for c in contacts if query.lower() in c["name"].lower()]

def filter_by_tag(tag):
    return [c for c in contacts if tag in c["tags"]]

def list_unique_tags():
    all_tags = set()
    for c in contacts:
        all_tags = all_tags | c["tags"]
    return all_tags

def show_contact(contact):
    print(f"Name:  {contact['name']}")
    print(f"Email: {contact['email']}")
    print(f"Phone: {contact['phone']}")
    print(f"Tags:  {', '.join(contact['tags'])}")
    print("-" * 30)

def main():
    while True:
        print("\n1. Add contact")
        print("2. Remove contact")
        print("3. Search by name")
        print("4. Filter by tag")
        print("5. List all tags")
        print("6. Show all contacts")
        print("7. Quit")

        choice = input("\nChoose (1-7): ")

        if choice == "1":
            name  = input("Name:  ").strip()
            email = input("Email: ").strip()
            phone = input("Phone: ").strip()
            tags  = set(input("Tags (comma separated): ").split(","))
            tags  = {t.strip().lower() for t in tags}
            add_contact(name, email, phone, tags)
            print(f"'{name}' added!")

        elif choice == "2":
            name = input("Name to remove: ").strip()
            remove_contact(name)
            print(f"'{name}' removed!")

        elif choice == "3":
            query = input("Search name: ").strip()
            results = search_by_name(query)
            if results:
                for c in results:
                    show_contact(c)
            else:
                print("No contacts found.")

        elif choice == "4":
            tag = input("Filter by tag: ").strip().lower()
            results = filter_by_tag(tag)
            if results:
                for c in results:
                    show_contact(c)
            else:
                print(f"No contacts with tag '{tag}'.")

        elif choice == "5":
            tags = list_unique_tags()
            print(f"All tags: {', '.join(tags)}")

        elif choice == "6":
            if not contacts:
                print("No contacts yet.")
            for c in contacts:
                show_contact(c)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

main()