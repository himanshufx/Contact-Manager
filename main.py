import json

class Contact:
    def __init__(self, name, email, number):
        self.name = name
        self.email = email
        self.number = number

    def display_info(self):
        return f"Name: {self.name}, Email: {self.email}, Number: {self.number}"

    def update_info(self, field, new_value):
        if field == "name":
            self.name = new_value
        elif field == "email":
            self.email = new_value
        elif field == "number":
            self.number = new_value
        return f"Name: {self.name}, Email: {self.email}, Number: {self.number}"

    def validate_info(self):
        if self.name == " ":
            print("Enter name please...")
        elif self.email == " ":
            print("Enter email please...")
        elif "@" not in self.email:
            print("Your email have missing @, Enter verified email!")
        elif self.number == " ":
            print("Enter number!")
        elif len(self.number) < 10:
            print("Number have 10 number atleast!")
            return False

        return True

class Contact_Manager:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        if not contact.validate_info():
            print("Invalid contact information!")
            return

        for existing_contact in self.contacts:
            if existing_contact.email == contact.email:
                print("Email is already used!")
                return
            elif existing_contact.number == contact.number:
                print("Number is already used!")
                return

        self.contacts.append(contact)

    def view_contacts(self):
        if not self.contacts:
            print("No contact in contacts!")
        for contact in self.contacts:
            print(contact.display_info())

    def find_contact(self):
        query = input("Enter name, email or number to search: ")
        for existing_contact in self.contacts:
            if query.lower() in existing_contact.name.lower() or query.lower() in existing_contact.email.lower() or query in str(existing_contact.number):
                return existing_contact

        return None

    def search_contact(self):
        contact = self.find_contact()
        if contact:
            print(contact.display_info())
        else:
            print("Contact not found")

    def update_contact(self):
        contact = self.find_contact()
        if contact:
            updated_contact = input("Do you want to update (name/email/number), Enter the field: ").lower()
            if updated_contact in ["name","email","number"]:
                new_value = input("Enter new detail: ")
                old_value = getattr(contact, updated_contact)
                print(contact.update_info(updated_contact, new_value))

            if not contact.validate_info():
                contact.update_info(updated_contact, old_value)
                print("Update failed!")

        else:
            print("Contact not found!")

    def delete_contact(self):
        contact = self.find_contact()
        if contact:
            self.contacts.remove(contact)
            print("Contact removed successfully!")
        else:
            print("Contact not found!")

    def save_contact(self, filename="contact.json"):
        file_data = []
        for exits_contact in self.contacts:
            dict = {"Name": exits_contact.name, "Email": exits_contact.email, "Number": exits_contact.number}
            file_data.append(dict)

        with open (filename, "w") as f:
            json.dump(file_data, f)


    def load_contact(self, filename="contact.json"):
        try:
            with open (filename, "r") as f:
                data = json.load(f)
                for contact_data in data:
                    contact = Contact(name=contact_data['Name'],email=contact_data['Email'],number=contact_data['Number'])
                    self.contacts.append(contact)

        except FileNotFoundError:
            print("File not found!")

def main():
    contact_manager = Contact_Manager()
    contact_manager.load_contact()

    while True:
        try:
            print("\n===== CONTACT MANAGEMENT SYSTEM =====")

            print("\n1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Update Contact")
            print("5. Delete Contact")
            print("6. Save Contacts")
            print("7. Exit")

            user = int(input("\nEnter your choice: "))

            if user == 1:
                name = input("\nEnter name: ")
                email = input("Enter email: ")
                number = input("Enter number: ")

                contact = Contact(name, email, number)
                contact_manager.add_contact(contact)
                print("Contact added!")

            elif user == 2:
                contact_manager.view_contacts()

            elif user == 3:
                contact_manager.search_contact()

            elif user == 4:
                contact_manager.update_contact()

            elif user == 5:
                contact_manager.delete_contact()

            elif user == 6:
                contact_manager.save_contact()

            elif user == 7:
                print("Thanks for coming!")
                break

        except ValueError:
            print("Choose valid answers!")

if __name__ == "__main__":
    main()