class ConceptFinder:

    def __init__(self):
        self.concepts = {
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

    def search_concept(self, concept):
        if concept in self.concepts:
            print("\n=== Python Concept Finder ===")
            print("Concept:", concept.title())
            print("Explanation:", self.concepts[concept])
        else:
            print("Concept not found")

    def show_concepts(self):
        print("\nAvailable Concepts:")
        for concept in self.concepts:
            print("-", concept)


finder = ConceptFinder()

finder.show_concepts()

while True:
    concept = input("\nEnter concept (or exit): ").lower()

    if concept == "exit":
        print("Goodbye!")
        break

    finder.search_concept(concept)
        