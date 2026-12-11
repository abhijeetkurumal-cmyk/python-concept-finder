concepts = {
    "list": "Stores multiple items",
    "tuple": "Immutable collection",
    "set": "Stores unique values",
    "dictionary": "Stores key-value pairs",
    "string": "Stores text data",
    "integer": "Stores whole numbers",
    "float": "Stores decimal numbers",
    "function": "Reusable block of code",
    "class": "Blueprint for creating objects",
    "object": "Instance of a class",
    "inheritance": "Allows child class to inherit parent properties",
    "polymorphism": "Same method behaves differently",
    "encapsulation": "Hides data from outside access",
    "loop": "Repeats a block of code",
    "exception": "Handles runtime errors"
}

print("=== Python Concept Finder V3 ===")
print("Type 'all' to see all concepts")
print("Type 'exit' to quit")

while True:

    concept = input("\nEnter Python concept: ").lower()

    if concept == "exit":
        print("Goodbye!")
        break

    elif concept == "all":
        print("\nAvailable Concepts:")
        for item in concepts:
            print(item)

    elif concept in concepts:
        print("\n=== Python Concept Finder ===")
        print("Concept:", concept.title())
        print("Explanation:", concepts[concept])

    else:
        print("Concept not found")
