# Python-Module-01
# CodeCultivation: Object-Oriented Garden Systems

A comprehensive digital garden ecosystem project designed to teach advanced Python concepts through building practical garden management tools.

## 📋 Project Overview

This project progresses from basic Python program structure to advanced Object-Oriented Programming (OOP) concepts. Each exercise builds upon previous ones to create a complete digital garden management system.

**Version:** 1.0
**Python Version:** 3.10+

## 🌱 Completed Exercises

### 📊 Concept Progression Table

| Exercise | Main Concept | Key Features | Difficulty |
|----------|-------------|--------------|------------|
| **Ex 0** | Program Entry | `if __name__ == "__main__"`, variables, print | ⭐ |
| **Ex 1** | Classes & Objects | `class`, `__init__`, attributes | ⭐⭐ |
| **Ex 2** | Instance Methods | Object behavior, state modification | ⭐⭐ |
| **Ex 3** | Constructors | Parameterized initialization, factory pattern | ⭐⭐⭐ |
| **Ex 4** | Encapsulation | Getters/setters, data validation, protection | ⭐⭐⭐ |
| **Ex 5** | Inheritance | Parent-child classes, `super()`, polymorphism | ⭐⭐⭐⭐ |
| **Ex 6** | Advanced OOP | Nested classes, class/static methods, multi-level inheritance | ⭐⭐⭐⭐⭐ |

---

### 🌱 Completed Exercises

### Exercise 0: Planting Your First Seed
**File:** `ex0/ft_garden_intro.py`

Introduction to Python program execution and the `if __name__ == "__main__"` pattern.

**Concepts Covered:**
- Program entry points
- Basic variable usage
- Print formatting

**Example Output:**
```
=== Welcome to My Garden ===
Plant: Rose
Height: 25cm
Age: 30 days
=== End of Program ===
```

---

### Exercise 1: Garden Data Organizer
**File:** `ex1/ft_garden_data.py`

Introduction to classes and object creation for organizing plant data.

**Concepts Covered:**
- Class definition
- `__init__` constructor
- Instance attributes
- Creating multiple objects

**Features:**
- Plant class with name, height, and age attributes
- Registry of multiple plants
- Organized data display

**Example Output:**
```
=== Garden Plant Registry ===
Rose: 25cm, 30 days old
Sunflower: 80cm, 45 days old
Cactus: 15cm, 120 days old
```

---

### Exercise 2: Plant Growth Simulator
**File:** `ex2/ft_plant_growth.py`

Adding behaviors and methods to classes.

**Concepts Covered:**
- Instance methods
- Object state modification
- Encapsulation of behavior

**Features:**
- `grow()` method to increase plant height
- `age()` method to increase plant age
- `get_info()` method to retrieve plant status
- Week-long growth simulation

**Example Output:**
```
=== Day 1 ===
Rose: 25cm, 30 days old
=== Day 7 ===
Rose: 31cm, 36 days old
Growth this week: +6cm
```

---

### Exercise 3: Plant Factory
**File:** `ex3/ft_plant_factory.py`

Streamlining object creation with proper initialization.

**Concepts Covered:**
- Constructor parameters
- Object initialization
- Bulk object creation

**Features:**
- Parameterized plant creation
- Multiple plant instantiation
- Factory-style output display

**Example Output:**
```
=== Plant Factory Output ===
Created: Rose (25cm, 30 days)
Created: Oak (200cm, 365 days)
Created: Cactus (5cm, 90 days)
Created: Sunflower (80cm, 45 days)
Created: Fern (15cm, 120 days)
Total plants created: 5
```

---

### Exercise 4: Garden Security System
**File:** `ex4/ft_garden_security.py`

Data protection and validation through encapsulation.

**Concepts Covered:**
- Data encapsulation
- Getter and setter methods
- Input validation
- Error handling

**Features:**
- `SecurePlant` class with protected data
- `set_height()` and `set_age()` with validation
- `get_height()` and `get_age()` for safe access
- Rejection of negative values
- Error message display

**Example Output:**
```
=== Garden Security System ===
Plant created: Rose
Height updated: 25cm [OK]
Age updated: 30 days [OK]
Invalid operation attempted: height -5cm [REJECTED]
Security: Negative height rejected
Current plant: Rose (25cm, 30 days)
```

---

### Exercise 5: Specialized Plant Types
**File:** `ex5/ft_plant_types.py`

Inheritance and polymorphism with specialized plant types.

**Concepts Covered:**
- Class inheritance
- `super()` for parent initialization
- Specialized attributes and methods
- Code reuse through inheritance

**Features:**
- Base `Plant` class with common features
- `Flower` class with color and `bloom()` method
- `Tree` class with trunk diameter and `produce_shade()` method
- `Vegetable` class with harvest season and nutritional value
- Multiple instances of each specialized type

**Example Output:**
```
=== Garden Plant Types ===
Rose (Flower): 25cm, 30 days, red color
Rose is blooming beautifully!
Oak (Tree): 500cm, 1825 days, 50cm diameter
Oak provides 78 square meters of shade
Tomato (Vegetable): 80cm, 90 days, summer harvest
Tomato is rich in vitamin C
```

---

### Exercise 6: Garden Analytics Platform
**File:** `ex6/ft_garden_analytics.py`

Building a comprehensive analytics platform with advanced OOP features.

**Concepts Covered:**
- Nested classes
- Class methods and static methods
- Multi-level inheritance (3 levels)
- Class variables and instance tracking
- Complex system organization
- Different method types

**Features:**
- `GardenManager` class for managing multiple gardens
- Nested `GardenStats` helper class for analytics
- Inheritance chain: `Plant` → `FloweringPlant` → `PrizeFlower`
- Class method `create_garden_network()` for bulk creation
- Static method `validate_height()` for utility validation
- Garden registry system with class-level tracking
- Comprehensive reporting and scoring

**Example Output:**
```
=== Garden Management System Demo ===

Added Oak Tree to Alice's garden
Added Rose to Alice's garden
Added Sunflower to Alice's garden

Alice is helping all plants grow...
Oak Tree grew 1cm
Rose grew 1cm
Sunflower grew 1cm

=== Alice's Garden Report ===
Plants in garden:
- Oak Tree: 101cm
- Rose: 26cm, red flowers (blooming)
- Sunflower: 51cm, yellow flowers (blooming), Prize points: 10
Plants added: 3, Total growth: 3cm
Plant types: 1 regular, 1 flowering, 1 prize flowers

Garden scores - Alice: 188, Bob: 90

Height validation test: True
Total gardens managed: 2
```

---

## 🛠️ Technical Requirements

- **Python:** 3.10 or higher
- **Code Style:** flake8 compliant
- **Naming Conventions:**
  - Classes: `PascalCase`
  - Functions/Variables: `snake_case`
- **Documentation:** Docstrings for all functions, classes, and methods
- **Type Hints:** Encouraged for all functions and methods

## 📁 Project Structure

```
CodeCultivation/
├── ex0/
│   └── ft_garden_intro.py
├── ex1/
│   └── ft_garden_data.py
├── ex2/
│   └── ft_plant_growth.py
├── ex3/
│   └── ft_plant_factory.py
├── ex4/
│   └── ft_garden_security.py
├── ex5/
│   └── ft_plant_types.py
├── ex6/
│   └── ft_garden_analytics.py
└── README.md
```

## 🎯 Learning Objectives

Throughout this project, you will:
- ✅ Understand Python program structure and execution
- ✅ Master class creation and object instantiation
- ✅ Implement instance methods and behaviors
- ✅ Apply data encapsulation and validation
- ✅ Use inheritance for code reuse
- ✅ Organize complex systems with nested classes
- ✅ Implement static and class methods
- ✅ Design multi-level inheritance hierarchies
- ✅ Build scalable software architectures

## 🧪 Running the Exercises

Each exercise can be run independently:

```bash
# Exercise 0
python3 ex0/ft_garden_intro.py

# Exercise 1
python3 ex1/ft_garden_data.py

# Exercise 2
python3 ex2/ft_plant_growth.py

# Exercise 3
python3 ex3/ft_plant_factory.py

# Exercise 4
python3 ex4/ft_garden_security.py

# Exercise 5
python3 ex5/ft_plant_types.py

# Exercise 6
python3 ex6/ft_garden_analytics.py
```

## 🤖 AI Usage Guidelines

This project encourages responsible AI usage:
- ✅ Use AI to reduce repetitive tasks
- ✅ Develop prompting skills
- ✅ Understand generated code completely
- ❌ Don't copy-paste without understanding
- ❌ Don't rely solely on AI without peer review

**Remember:** You must be able to explain and defend any code you submit.

## 📝 Key Programming Concepts

### Advanced OOP Features (Exercise 6)

**Nested Classes:**
```python
class GardenManager:
    class GardenStats:  # Nested helper class
        def __init__(self):
            self.plants_added = 0
```
- Organize related functionality within a parent class
- Helper classes that logically belong inside another class
- Access: `GardenManager.GardenStats()`

**Class Methods:**
```python
@classmethod
def create_garden_network(cls, garden_names):
    # Works on the class itself, not instances
    return [cls(name) for name in garden_names]
```
- Operate on the class itself, not specific instances
- Use `cls` parameter instead of `self`
- Factory methods and alternative constructors
- Access class variables and create new instances

**Static Methods:**
```python
@staticmethod
def validate_height(height):
    # Utility function that doesn't need instance or class
    return height >= 0
```
- Utility functions that belong to the class logically
- Don't need access to instance (`self`) or class (`cls`)
- Pure functions that work independently

**Class Variables:**
```python
class GardenManager:
    total_gardens = 0  # Shared across all instances
    gardens_registry = {}
```
- Shared data across all instances
- Track class-level information
- Different from instance variables

**Multi-Level Inheritance:**
```
Plant (base)
  ↓
FloweringPlant (adds color, bloom)
  ↓
PrizeFlower (adds prize points)
```
- Chain of inheritance creating specialization hierarchy
- Each level adds specific features
- Use `super()` to call parent class methods

### Object-Oriented Programming Pillars

1. **Encapsulation** (Ex 4)
   - Protecting data integrity
   - Controlled access through methods
   - Validation before modification

2. **Inheritance** (Ex 5)
   - Code reuse through parent-child relationships
   - Specialized behaviors in subclasses
   - `super()` for parent initialization

3. **Polymorphism** (Ex 5)
   - Different plant types with unique methods
   - Common interface with specialized implementations

4. **Abstraction** (All exercises)
   - Modeling real-world entities
   - Hiding implementation details
   - Focusing on essential features

## 🎓 Evaluation Tips

During defense, be prepared to:
- Explain programming concepts clearly
- Demonstrate inheritance relationships
- Extend code with new functionality
- Justify design decisions
- Show understanding of OOP principles
- Explain the difference between instance, class, and static methods
- Demonstrate when to use nested classes vs separate classes
- Trace inheritance chains and method resolution

## 🔍 Quick Reference Guide

### Method Types (Exercise 6)

```python
class Example:
    # Instance method - needs self, works with instance data
    def instance_method(self):
        return self.data

    # Class method - needs cls, works with class data
    @classmethod
    def class_method(cls):
        return cls.class_variable

    # Static method - needs neither, utility function
    @staticmethod
    def static_method():
        return "No instance or class needed"
```

### When to Use Each:
- **Instance methods**: Need to access/modify instance data (most common)
- **Class methods**: Factory methods, alternative constructors, class-level operations
- **Static methods**: Utility functions logically related to the class

### Inheritance Best Practices:
```python
class Parent:
    def __init__(self, name):
        self.name = name

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)  # Call parent constructor
        self.age = age
```

### Common Patterns:
- **Factory Pattern** (Ex 3): Streamlined object creation
- **Encapsulation** (Ex 4): Protect data with getters/setters
- **Inheritance** (Ex 5): Reuse code through parent-child relationships
- **Composition** (Ex 6): Nested classes for complex systems

## 📚 Additional Resources

- Python Official Documentation: https://docs.python.org/3/
- PEP 8 Style Guide: https://pep8.org/
- flake8 Linter: https://flake8.pycqa.org/

## 👥 Author

Created as part of the CodeCultivation learning module.

---

**Status:** All exercises (0-6) completed! ✅
