# list
listName = ['tuan', 'nam', 'anh', 'hung']

def create_item(): # function to create a new item
    newname = input("Enter the new name: ")
    if newname in listName:
        print(f"'{newname}' already exists in the list.")
    else:
        listName.append(newname)
        print(f"'{newname}' has been added to the list.")

def update_item(): # function to update an existing item
    item = input("Enter the name to update: ")
    if item in listName:
        index = listName.index(item) # 1
        newname = input("Enter the new name: ")
        listName[index] = newname
    else:
        print(f"'{item}' not found in the list.")

def delete_item(): # function to delete an existing item
    item = input("Enter the name to delete: ")
    if item in listName:
        listName.remove(item)
        print(f"'{item}' has been removed from the list.")
    else:
        print(f"'{item}' not found in the list.")

def sort_item(): # function to sort the list
    listName.sort()
    print("The list has been sorted.")

while True:
    print("\nCurrent List:", listName)
    print("Menu:")
    print("1. Create Item")
    print("2. Update Item")
    print("3. Delete Item")
    print("4. Sort Items")
    print("5. Print All Items")
    print("6. Exit")

    choice = int(input("Enter your choice (1-5): "))
        
    if choice == 1:
        create_item()
    elif choice == 2:
        update_item()  
    elif choice == 3:
        delete_item()
    elif choice == 4:
        # sort_items()   
        sort_item() 
        print("Sort Items functionality is not implemented yet.")
    elif choice == 5:
        for item in listName:
            print(item)
    elif choice == 6:
        break    
    else:
        print("Invalid menu. Please select a valid option.")