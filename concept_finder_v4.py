concepts = {
    "list": "Stores multiple items",
    "tuple": "Immutable collection",
    "set": "Stores unique values",
    "dictionary": "Stores key-value pairs",
    "string": "Stores text data"
}

print("=== Python Concept Finder V4 ===")

while True:

    print("\n1. Search Concept")
    print("2. Show All Concepts")
    print("3. Add New Concept")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        concept = input("Enter concept: ").lower()

        if concept in concepts:
            print("Explanation:", concepts[concept])
        else:
            print("Concept not found")

    elif choice == "2":

        print("\nAvailable Concepts:")
        for item in concepts:
            print("-", item)

    elif choice == "3":

        new_concept = input("Enter new concept: ").lower()
        explanation = input("Enter explanation: ")

        concepts[new_concept] = explanation

        print("Concept added successfully!")

    elif choice == "4":

        print("Goodbye!")
        break

    else:
        print("Invalid choice")