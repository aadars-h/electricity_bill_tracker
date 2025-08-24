import mysql.connector


db = mysql.connector.connect(
    host="localhost",
    user="root",          
    password="151082",  
    database="contactbook"
)

cursor = db.cursor()

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)",
                   (name, phone, email))
    db.commit()
    print(" Contact added!")

def view_contacts():
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    print("\n--- Contact List ---")
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Phone: {row[2]}, Email: {row[3]}")
    print("---------------------\n")

def update_contact():
    contact_id = input("Enter contact ID to update: ")
    new_phone = input("Enter new phone: ")
    new_email = input("Enter new email: ")

    cursor.execute("UPDATE contacts SET phone=%s, email=%s WHERE id=%s",
                   (new_phone, new_email, contact_id))
    db.commit()
    print(" Contact updated!")

def delete_contact():
    contact_id = input("Enter contact ID to delete: ")
    cursor.execute("DELETE FROM contacts WHERE id=%s", (contact_id,))
    db.commit()
    print(" Contact deleted!")

while True:
    print("\n Contact Book Menu:")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print(" Exit ")
        break
    else:
        print(" Invalid choice")
