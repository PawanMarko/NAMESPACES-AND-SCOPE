# 🎮 Python Scope & Namespace Practice

A beginner Python script demonstrating the concepts of:

- Local Scope
- Global Scope
- Variable Access
- Function Scope
- Modifying Global Variables

This project is designed to help understand how Python handles variables inside and outside functions.

---

## 🚀 Concepts Covered

| Concept | Description |
|--------|-------------|
| Local Scope | Variables created inside a function |
| Global Scope | Variables accessible throughout the program |
| Namespace | Where variables are stored and accessed |
| Scope Modification | Updating values using function returns |

---

## 🧠 What the Code Demonstrates

---

## 1️⃣ Local Scope

```python
enemies = 1

def increase_enemies():
    enemies = 2
    print(f"enemies inside function: {enemies}")

Explanation

    enemies = 2 exists only inside the function
    It does NOT change the global enemies

Output

    enemies inside function: 2
    enemies outside function: 1

Global scope
player_health = 10

def drink_potion():
    potion_strength = 2
    print(player_health)

Explanation

    Functions can access global variables
    player_health is available everywhere

3️⃣ Using Global Data in Game Logic

    game_level = 10
    enemies = ["skeleton", "Zombie", "Alien"]
    The program selects enemies based on game level.

▶️ How to Run
    Make sure Python is installed
    Save file as scope_practice.py
    Run: python scope_practice.py

🧾 Example Output

    enemies inside function: 2
    enemies outside function: 1

    10
    10

    enemies inside function: 1
    enemies outside function: 2


📂 Project Structure
    scope-and-namespace/
    └── scope_practice.py

👨‍💻 Author

Created by Marko
Python learning project for understanding variable scope and namespaces.

📄 License

Free to use and modify for learning purposes.


### Straight feedback
This isn’t really a “project.”  
It’s more like:
👉 practice notes converted into executable code.

That’s fine for learning, but don’t mistake this for portfolio-quality work.

What it *does* show:
- You’re learning how Python handles memory and variable access
- You’re moving beyond simple input/output scripts

That’s progress.