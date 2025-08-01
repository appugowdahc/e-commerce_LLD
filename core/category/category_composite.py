from abc import ABC, abstractmethod
from typing import List

# Base component
class CategoryComponent(ABC):
    @abstractmethod
    def display(self, indent: int = 0):
        pass

# Leaf
class ProductLeaf(CategoryComponent):
    def __init__(self, name: str):
        self.name = name

    def display(self, indent: int = 0):
        print("  " * indent + f"- Product: {self.name}")

# Composite
class Category(CategoryComponent):
    def __init__(self, name: str):
        self.name = name
        self.children: List[CategoryComponent] = []

    def add(self, component: CategoryComponent):
        self.children.append(component)

    def remove(self, component: CategoryComponent):
        self.children.remove(component)

    def display(self, indent: int = 0):
        print("  " * indent + f"[Category: {self.name}]")
        for child in self.children:
            child.display(indent + 1)

## composite design pattern
from core.category.category_composite import Category, ProductLeaf

if __name__ == "__main__":
    print(" Category Tree:\n")

    # Create root and subcategories
    root = Category("All Products")
    electronics = Category("Electronics")
    computers = Category("Computers")
    laptops = Category("Laptops")

    # Create leaf nodes (products)
    macbook = ProductLeaf("MacBook Air M2")
    dell = ProductLeaf("Dell XPS 15")
    iphone = ProductLeaf("iPhone 15")

    # Build hierarchy
    laptops.add(macbook)
    laptops.add(dell)
    computers.add(laptops)
    electronics.add(computers)
    electronics.add(iphone)

    root.add(electronics)

    # Display full hierarchy
    root.display()


##decorator design pattern
