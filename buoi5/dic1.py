myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

for item in myfamily.values():
    print(item)

choices = []

while True:
    print ("\nMenu:")
    print ("1. Add new family")
    print ("2. Change name of child")
    print ("3. Change year of child")
    print ("4. Print all children")
    print ("5. Exit")

    
    choice = input("Choose an option: ")
    #Add
    if choice == "1":
        new_family_key = input("Enter new family key: ")
        if new_family_key in myfamily:
            print(f"'{new_family_key}' already exists.")
        else:
            name = input("Enter name of child: ")
            year = input("Enter year of child: ")
            myfamily[new_family_key] = {"name": name, "year": year}
            print(f"'{new_family_key}' has been added.")

    #Update
    choices.append(choice)
    choice_family = input("Enter key family to access info: ")
    if choice_family not in myfamily:
        print("Invalid key family. Please try again.")
        continue
    else:
        #Change name in family
        if choice == "2":
            new_name = input("Enter new name: ")
            myfamily[choice_family]["name"] = new_name
            print(f"Name of {choice_family} has been changed to {new_name}.")
        #Change year in family
        elif choice == "3":
            new_year = input("Enter new year: ")
            myfamily[choice_family]["year"] = new_year
            print(f"Year of {choice_family} has been changed to {new_year}.")
        #Print all data
        elif choice == "4":
            for key, value in myfamily.items():
                print(f"{key}: Name - {value['name']}, Year - {value['year']}")
        elif choice == "5":
            break
        else:
            print("Invalid option. Please try again.")
    

    