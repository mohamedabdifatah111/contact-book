import json
import re
import os

DATA_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def validate_email(email):
    if not email: return True
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 7

def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    
    if phone in contacts:
        print("Error: A contact with this phone number already exists.")
        return

    if not validate_phone(phone):
        print("Error: Invalid phone format.")
        return

    email = input("Enter email (optional): ").strip()
    if email and not validate_email(email):
        print("Error: Invalid email format.")
        return

    contacts[phone] = {"name": name, "email": email}
    save_contacts(contacts)
    print(f"Contact for {name} saved!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    
    print("\n--- All Contacts ---")
    for phone, info in sorted(contacts.items(), key=lambda x: x[1]['name']):
        print(f"Name: {info['name']} | Phone: {phone} | Email: {info['email']}")

def search_contact(contacts):
    query = input("Search by name or phone: ").lower()
    found = False
    for phone, info in contacts.items():
        if query in info['name'].lower() or query in phone:
            print(f"Found: {info['name']} - {phone} ({info['email']})")
            found = True
    if not found:
        print("No matching contact.")

def update_contact(contacts):
    phone = input("Enter the phone number of the contact to update: ")
    if phone in contacts:
        print("Leave blank to keep current value.")
        new_name = input(f"New name ({contacts[phone]['name']}): ").strip()
        new_email = input(f"New email ({contacts[phone]['email']}): ").strip()
        
        if new_name: contacts[phone]['name'] = new_name
        if new_email: 
            if validate_email(new_email):
                contacts[phone]['email'] = new_email
            else:
                print("Invalid email. Update skipped for email field.")
        
        save_contacts(contacts)
        print("Contact updated.")
    else:
        print("Contact not found.")

def delete_contact(contacts):
    phone = input("Enter the phone number to delete: ")
    if phone in contacts:
        confirm = input(f"Delete {contacts[phone]['name']}? (y/n): ")
        if confirm.lower() == 'y':
            del contacts[phone]
            save_contacts(contacts)
            print("Contact deleted.")
    else:
        print("Contact not found.")

def main():
    contacts = load_contacts()
    while True:
        print("\n--- Contact Book ---")
        print("1. Add Contact\n2. View Contacts\n3. Search\n4. Update\n5. Delete\n6. Exit")
        choice = input("Select an option: ")

        if choice == '1': add_contact(contacts)
        elif choice == '2': view_contacts(contacts)
        elif choice == '3': search_contact(contacts)
        elif choice == '4': update_contact(contacts)
        elif choice == '5': delete_contact(contacts)
        elif choice == '6': break
        else: print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()