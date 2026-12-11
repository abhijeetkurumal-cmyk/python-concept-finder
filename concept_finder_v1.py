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
concept = input("Enter Python concept: ").lower()

if concept in concepts:
    print("\n=== Python Concept Finder ===")
    print("Concept:", concept.title())
    print("Explanation:", concepts[concept])
else:
    print("Concept not found")