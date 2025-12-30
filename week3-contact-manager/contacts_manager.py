# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
from datetime import datetime
import csv
import os

DATA_FILE = "contacts_data.json"

# ---------------- VALIDATION FUNCTIONS ---------------- #

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# ---------------- FILE HANDLING ---------------- #

def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    print("✅ No existing contacts file found. Starting fresh.")
    return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)
    print("✅ Contacts saved to contacts_data.json")

# ---------------- CONTACT FUNCTIONS ---------------- #

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return

    phone = input("Enter phone number: ").strip()
    valid, phone = validate_phone(phone)
    if not valid:
        print("Invalid phone number!")
        return

    email = input("Enter email (optional): ").strip()
    if email and not validate_email(email):
        print("Invalid email format!")
        return

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group,
        "updated_at": datetime.now().isoformat()
    }

    save_contacts(contacts)
    print(f"✅ Contact '{name}' added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 50)

    for name, info in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info['email']:
            print(f"   📧 {info['email']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)

def search_contact(contacts):
    term = input("Enter name to search: ").lower()
    found = False

    for name, info in contacts.items():
        if term in name.lower():
            print(f"👤 {name} | 📞 {info['phone']}")
            found = True

    if not found:
        print("No contacts found.")

def delete_contact(contacts):
    name = input("Enter contact name to delete: ").strip()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"✅ Contact '{name}' deleted.")
    else:
        print("Contact not found.")

def export_to_csv(contacts):
    with open("contacts.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email", "Group"])
        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"], info["group"]])
    print("✅ Contacts exported to contacts.csv")

def show_statistics(contacts):
    print("\n--- CONTACT STATISTICS ---")
    print(f"Total Contacts: {len(contacts)}")

    groups = {}
    for contact in contacts.values():
        groups[contact["group"]] = groups.get(contact["group"], 0) + 1

    for group, count in groups.items():
        print(f"{group}: {count}")

# ---------------- MAIN MENU ---------------- #

def main():
    contacts = load_contacts()

    while True:
        print("\n==============================")
        print("        MAIN MENU")
        print("==============================")
        print("1. Add New Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. View All Contacts")
        print("5. Export to CSV")
        print("6. View Statistics")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            view_contacts(contacts)
        elif choice == "5":
            export_to_csv(contacts)
        elif choice == "6":
            show_statistics(contacts)
        elif choice == "7":
            save_contacts(contacts)
            print("Thank you for using Contact Management System!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
