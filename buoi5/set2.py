emails = {}

def create_email():
    email = input("Enter new email: ")
    if email in emails:
        print(f"'{email}' already exists.")
    else:
        emails[email] = True
        print(f"'{email}' has been added.")

def update_email():
    old_email = input("Enter the email to update: ")
    if old_email in emails:
        updated_email = input("Enter the new email: ")
        emails[updated_email] = emails.pop(old_email)
        print(f"'{old_email}' has been updated to '{updated_email}'.") 

def delete_email():
    email = input("Enter the email to delete: ")
    if email in emails:
        del emails[email]
        print(f"'{email}' has been deleted.")

def sort_emails():
    sorted_emails = sorted(emails.keys())
    print("Sorted Emails:")
    for email in sorted_emails:
        print(email)

while True:
    print ("\n Current Emails:", emails)

    print("Menu:")
    print("1. Create Email")
    print("2. Update Email")
    print("3. Delete Email")
    print("4. Sort Emails")
    print("6. Exit")

    choice = int(input("Enter your choice (1-6): "))

    if choice == 1:
        create_email()
    elif choice == 2:
        update_email()
    elif choice == 3:
        delete_email()
    elif choice == 4:
        sort_emails()
    elif choice == 6:
        break