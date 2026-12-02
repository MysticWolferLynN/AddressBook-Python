# Code Your Import statments below to import your Contacts class as well as your search and sorting functions (you will build these yourself!!!!):

# ---------------------------------------- DO NOT MODIFY THE CODE BELOW THIS LINE ! IF YOU MODIFY THE BELOW CODE YOU WILL GET A 0 ! ---------------------------------------- #
# THIS CODE IS NECESSARY TO RUN YOUR FILES! 
#these imports let us create fake data below
#if the import does not work, open your Terminal and type: pip install Faker
from faker import Faker
# random lets the contact_list be extra shuffled so you can do your sorting algorithm
import random
#fake lets us create fake data
fake = Faker()

# Creates 11 instances of the Contact class (WHICH YOU MUST BUILD -- SEE PHONE_INFORMATION.PY), 10 of which use entirely random fake data
# NOTE: all of these calls (fake.first_name(), etc) return a string 
person1 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person2 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person3 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person4 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person5 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person6 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person7 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person8 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person9 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person10 = Contact(fake.first_name(), fake.last_name(), fake.phone_number())
person11 = Contact("Stephen", "Colbert", fake.phone_number())

# THIS IS THE CONTACT LIST YOU WILL BE USING BELOW to SEARCH THROUGH
contact_list = [person1, person2, person3, person4, person5, person6, person7, person8, person9, person10, person11]
# THE LIST HAS BEEN SHUFFLED. THIS WILL BE RANDOM EVERY TIME. YOU HAVE NO IDEA WHERE ANY CONTACT IS!
random.shuffle(contact_list)
# ---------------------------------------- DO NOT MODIFY THE CODE ABOVE THIS LINE ! IF YOU MODIFY THE ABOVE CODE YOU WILL GET A 0 ! ---------------------------------------- #

# Code the remainder of your program below. See assignment for requirements.
from phone_information import Contact
from algorithms import merge_sort, binary_search

def show_contacts():
    print("\n================= ADDRESS BOOK =================")

    for contact in contact_list:
        print(
            contact.first_name,
            contact.last_name,
            contact.phone_number
        )

    print("n==================================")


def add_contact():
    first_name = input("Enter the furst name: ")
    last_name = input("Eneter the last name: ")
    phone_number = input("Entert the phone number: ")

    new_contact = Contact(first_name, last_name, phone_number)

    contact_list.append(new_contact)

    contact_list[:] = merge_sort(contact_list)

    print("\nContact successfully added!")

    def find_contact():
        first_name = input("Enter the contact's first name: ")
        last_name = input("Enter the contact's last name: ")

        result = binary_search(contact_list, first_name, last_name)

        if result is not None:
            print("\nContact found!")
            print("First Name:", result.first_name)
            print("Last Name:", result.last_name)
            print("Phone Number:", result.phone_number)
        else:
            print("\nContacts not found.")


    while True:
        print("\n============= ADDRESS BOOK MENU ===============")
        print("1. Show all contacts")
        print("2. Add a new contact")
        print("3. Search for a specific contact")
        print("4. Quit the program")
        print("==============================================")

        choice = input("Please choose an option 1-4): ")
        if choice == "1":
            show_contacts()
        
        elif choice == "2":
            add_contact()

        elif choice == "3":
            find_contact()

        elif choice == "4":
            print("\nThank you for using the Address Book!")

        else:
            print("\nThat is not an appropriate choice. please try again.")





