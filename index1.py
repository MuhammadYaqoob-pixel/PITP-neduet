student = []

while True:
    print("\na: add")
    print("b: view list")
    print("c: search student by name")
    print("d: update marks")
    print("e: exit")
    choice = input("enter your choice: ").lower()


    if choice == 'a':
        name = input("enter student name: ")
        age = int(input("enter student age: "))
        while age < 0:
            print("age can never be negative")
            age = int(input("enter age again: "))

        marks = float(input("enter marks: "))
        while marks < 0:
            print("marks can never be negative")
            marks = float(input("enter marks again: "))

        student.append({"name": name, "age": age, "marks": marks})
        print("student added successfully!")

    
    elif choice == 'b':
        if not student:
            print("no student")
        else:
            print("student list:")
            for i, s in enumerate(student, 1):
                print(f"{i}. Name: {s['name']} | Age: {s['age']} | Marks: {s['marks']}")

    
    elif choice == 'c':
        search_name = input("enter a name to search: ")
        found = False

        for s in student:
            if s['name'].lower() == search_name.lower():
                print(f"Found → Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}")
                found = True

        if not found:
            print("no student found")

    
    elif choice == 'd':
        name = input("enter student name to update: ")
        found = False

        for s in student:
            if s['name'].lower() == name.lower():
                new_marks = float(input("enter new marks: "))
                while new_marks < 0:
                    print("marks can never be negative")
                    new_marks = float(input("enter new marks again: "))

                s['marks'] = new_marks
                print("marks updated successfully!")
                found = True
                break

        if not found:
            print("no student found")

    
    elif choice == 'e':
        break

    else:
        print("invalid choice")
