concepts = {
    "list": "Stores multiple items",
    "tuple": "Immutable collection",
    "set": "Stores unique values"
}

while True:

    print("\n1. Search")
    print("2. Show All")
    print("3. Add Concept")
    print("4. Save Concepts")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        concept = input("Enter concept: ").lower()

        if concept in concepts:
            print(concepts[concept])
        else:
            print("Concept not found")

    elif choice == "2":

        for item in concepts:
            print("-", item)

    elif choice == "3":

        name = input("Enter concept: ").lower()
        explanation = input("Enter explanation: ")

        concepts[name] = explanation

        print("Concept added!")

    elif choice == "4":

        file = open("concepts.txt", "w")

        for key, value in concepts.items():
            file.write(f"{key}: {value}\n")

        file.close()

        print("Concepts saved successfully!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
