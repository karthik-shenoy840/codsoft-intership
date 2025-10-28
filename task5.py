import json
import os

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def to_dict(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address
        }
class ContactBook:
    FILE_NAME = "contacts_data.json"

    def __init__(self):
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as f:
                    self.contacts = json.load(f)
            except json.JSONDecodeError:
                self.contacts = []
                with open(self.FILE_NAME, "w") as f:
                    json.dump(self.contacts, f)
        else:
            with open(self.FILE_NAME, "w") as f:
                json.dump([], f)
            self.contacts = []

    def save_contacts(self):
        with open(self.FILE_NAME, "w") as f:
            json.dump(self.contacts, f, indent=4)

    def add_contact(self):
        print("\n--- Add New Contact ---")
        name = input("Enter Name: ").strip()
        phone = input("Enter Phone Number: ").strip()
        email = input("Enter Email: ").strip()
        address = input("Enter Address: ").strip()

        if not name or not phone:
            print("Name and phone number are required!\n")
            return

        contact = Contact(name, phone, email, address)
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print("Contact added successfully!\n")
 
    def view_contacts(self):
        print("\n--- Contact List ---")
        if not self.contacts:
            print("No contacts found.\n")
            return
        for i, c in enumerate(self.contacts, 1):
            print(f"{i}. {c['name']} | {c['phone']} | {c['email']} | {c['address']}")
        print()

    def search_contact(self):
        keyword = input("\nEnter name or phone to search: ").lower()
        found = [c for c in self.contacts if keyword in c["name"].lower() or keyword in c["phone"]]

        if not found:
            print("No contacts found.\n")
            return

        print("\n--- Search Results ---")
        for c in found:
            print(f"Name: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}\n")

    def update_contact(self):
        name = input("\nEnter the name of the contact to update: ").strip().lower()

        for c in self.contacts:
            if c["name"].lower() == name:
                print("Leave blank to keep old value.")
                new_name = input(f"New Name ({c['name']}): ").strip()
                new_phone = input(f"New Phone ({c['phone']}): ").strip()
                new_email = input(f"New Email ({c['email']}): ").strip()
                new_address = input(f"New Address ({c['address']}): ").strip()

                if new_name:
                    c["name"] = new_name
                if new_phone:
                    c["phone"] = new_phone
                if new_email:
                    c["email"] = new_email
                if new_address:
                    c["address"] = new_address

                self.save_contacts()
                print("Contact updated successfully!\n")
                return

        print("Contact not found.\n")

    def delete_contact(self):
        name = input("\nEnter the name of the contact to delete: ").strip().lower()

        for c in self.contacts:
            if c["name"].lower() == name:
                self.contacts.remove(c)
                self.save_contacts()
                print("Contact deleted successfully!\n")
                return

        print("Contact not found.\n")

    def menu(self):
        while True:
            print("===== CONTACT BOOK =====")
            print("1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Update Contact")
            print("5. Delete Contact")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_contact()
            elif choice == "2":
                self.view_contacts()
            elif choice == "3":
                self.search_contact()
            elif choice == "4":
                self.update_contact()
            elif choice == "5":
                self.delete_contact()
            elif choice == "6":
                print("Exiting Contact Book")
                break
            else:
                print("Invalid choice, please try again.\n")

if __name__ == "__main__":
    cb = ContactBook()
    cb.menu()
