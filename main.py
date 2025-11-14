"""
Recipe Planner App — Step-by-Step Instructions (no code, only guidance)

Follow each numbered section to build your Tkinter + JSON recipe app.

This project integrates data storage/retrieval with user search, mimicking the functionality of a professional data management tool. It's an excellent way to learn about the structured storage of data using JSON.
"""
from json import JSONDecodeError
from tkinter import *
import json, os
from tkinter import messagebox

# =========================================================
# 1) SETUP
# =========================================================
# 1. Create a new Python file named `recipe_app.py`.
# 2. Import the necessary modules:
#    - tkinter and messagebox for GUI and alerts
#    - json for reading/writing data
#    - os for checking file existence
# 3. Define a constant for your data file name (e.g., "recipes.json").

DATA_FILE = "recipes.json"


# =========================================================
# 2) BUILD HELPER FUNCTIONS: load_data() and save_data()
# =========================================================
# 1. Use os.path.exists() to check if the JSON file exists.
# 2. If it exists:
#       - open the file in read mode
#       - use json.load(file) to read its contents into a Python dict
#       - handle json.JSONDecodeError in case the file is empty or corrupted
# 3. If it doesn’t exist, return an empty dictionary {}.

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            try:
                data = json.load(file)  # fix: use file, not DATA_FILE
            except JSONDecodeError:
                data = {}
    else:
        data = {}
    return data

# --- save_data(data) ---
# 1. Open the file in write mode.
# 2. Use json.dump(data, file, indent=4) to save the dictionary.
# 3. indent=4 makes the JSON easier to read.

def save_data(data):
    with open(DATA_FILE, "w") as file:  # fix: open file before dumping
        json.dump(data, file, indent=4)


# =========================================================
# 4) CREATE THE search_recipe() FUNCTION
# =========================================================
# Purpose: find a recipe in your saved JSON file and show details.
def search_recipe():
    recipe = recipe_entry.get().strip().capitalize()  # fix: assign back
    if recipe == "":
        messagebox.showerror(title="OOPS", message="Type a recipe name to search")
        return

    data = load_data()
    if recipe in data:
        instructions = data[recipe]["instructions"]
        ingredients = data[recipe]["ingredients"]
        messagebox.showinfo(
            title=recipe,
            message=f"Recipe: {recipe}\nInstructions: {instructions}\nIngredients: {ingredients}"
        )
    else:
        messagebox.showinfo(title="Not Found", message=f"No recipe found for {recipe}")


# =========================================================
# 5) CREATE THE add_recipe() FUNCTION
# =========================================================
# Purpose: collect new recipe info, validate it, and save to JSON.
def add_recipe():
    recipe = recipe_entry.get().strip().capitalize()
    instructions = instructions_entry.get().strip()
    ingredients = ingredients_entry.get().strip()

    # Validate that no field is empty
    if recipe == "" or instructions == "" or ingredients == "":
        messagebox.showerror(title="OOPS", message="All fields are required")
        return

    new_data = {recipe: {"ingredients": ingredients, "instructions": instructions}}
    data = load_data()

    # Check for duplicate
    if recipe in data:
        overwrite = messagebox.askyesno(
            title="Overwrite?",
            message=f"You already have a recipe for {recipe}. Overwrite?"
        )
        if not overwrite:
            return

    # Update dictionary and save
    data.update(new_data)
    save_data(data)
    messagebox.showinfo(title="Added!", message=f"Successfully added recipe for {recipe}!")

    # Clear entries
    recipe_entry.delete(0, END)
    ingredients_entry.delete(0, END)
    instructions_entry.delete(0, END)


# =========================================================
# 3) BUILD THE UI WINDOW
# =========================================================
# 1. Create a main window with Tk().
# 2. Set a title like “Recipe Search & Planner”.
# 3. Add padding using window.config(padx=40, pady=40).
# 4. Create Labels for:
#       - “Recipe Name:”
#       - “Ingredients (CSV):”
#       - “Instructions:”
# 5. Create Entry widgets for each field.
# 6. Arrange them using grid(row=?, column=?, sticky="ew").
# 7. Add two buttons:
#       - “Search” → connects to search_recipe()
#       - “Add Recipe” → connects to add_recipe()
# 8. Finally, call window.mainloop() to start the GUI loop.

window = Tk()
window.title("Recipe Search & Planner")
window.config(padx=40, pady=40)

# Labels
recipe_label = Label(text="Recipe Name:")
ingredients_label = Label(text="Ingredients:")
instructions_label = Label(text="Instructions:")

# Entries
recipe_entry = Entry()
ingredients_entry = Entry()
instructions_entry = Entry()

# Buttons
search_button = Button(text="Search Recipe", command=search_recipe)
add_button = Button(text="Add New Recipe", command=add_recipe)

# Layout
recipe_label.grid(row=1, column=1, sticky="ew")
ingredients_label.grid(row=2, column=1, sticky="ew")
instructions_label.grid(row=3, column=1, sticky="ew")

recipe_entry.grid(row=1, column=2, sticky="ew")
ingredients_entry.grid(row=2, column=2, sticky="ew", columnspan=2)
instructions_entry.grid(row=3, column=2, sticky="ew", columnspan=2)

search_button.grid(row=1, column=3, sticky="ew")
add_button.grid(row=4, column=2, sticky="ew", columnspan=2)

window.mainloop()

