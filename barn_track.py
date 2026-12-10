 # Name: Jontia Davis
 # Course: IS 3020
 # Project: The Barn Track - Equine Care, Check-up & Maintenance Manager


import csv

horses = []
expenses = []
# Load horse and expense records from CSV files

def load_data():
    """Read saved horse and expense records from CSV files into lists."""
    try:
        with open("data/horses.csv", mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                horses.append(row)
    except FileNotFoundError:
        print("horses.csv was not found.")

    try:
        with open("data/expenses.csv", mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
    except FileNotFoundError:
        print("expenses.csv was not found.")

# Save updated horse and expense lists back to CSV files
def save_data():
    """Write all current  horse and expense records back to CSV files."""
    horse_fields = ["name", "breed_workload", "medicine_notes", "last_checkup", "next_appointment"]
    with open("data/horses.csv", mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=horse_fields)
        writer.writeheader()
        writer.writerows(horses)

    expense_fields = ["horse_name", "date", "expense_type", "amount"]
    with open("data/expenses.csv", mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=expense_fields)
        writer.writeheader()
        writer.writerows(expenses)
# Display all horses in the barn
def view_horses():
    """Print every horse profile currently stored in the horses list."""
    print("\n--- All Horses ---")
    for horse in horses:
        print(horse["name"], "|", horse["breed_workload"], "| Meds:", horse["medicine_notes"], "| Last:", horse["last_checkup"], "| Next:", horse["next_appointment"])
# Add a new horse record to the horses list
def add_horse():
    """Prompt for a new horse's details and add it to the horses list."""
    name = input("Horse name: ")
    breed = input("Breed/Workload: ")
    meds = input("Medicine notes: ")
    last_date = input("Last checkup (YYYY-MM-DD): ")
    next_date = input("Next appointment (YYYY-MM-DD): ")
    horses.append({
        "name": name,
        "breed_workload": breed,
        "medicine_notes": meds,
        "last_checkup": last_date,
        "next_appointment": next_date
    })
    print(name, "added.")
# Update checkup dates or medicine notes for an existing horse
def update_care():
    """Find a horse by name and update its checkup dates and medicine notes."""
    target = input("Enter horse name to update: ")
    for horse in horses:
        if horse["name"].lower() == target.lower():
            horse["last_checkup"] = input("New last checkup (YYYY-MM-DD): ")
            horse["next_appointment"] = input("New next appointment (YYYY-MM-DD): ")
            horse["medicine_notes"] = input("New medicine notes: ")
            print("Care info updated.")
            return
        print("Horse not found.")
# Record a new expense for a valid horse
def add_expense():
    """Prompt for expense details, validate dollar amount, and save it ."""
    name = input("Horse name: ")
    date = input("Date (YYYY-MM-DD): ")
    exp_type = input("Expense type (Vet, Farrier, Meds): ")
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount. Enter numbers only.")
        return
    expenses.append({
        "horse_name": name,
        "date": date,
        "expense_type": exp_type,
        "amount": str(round(amount, 2)),
    })
    print("Expense added.")
# View a single horse's profile and itemized expense history
def view_one_horse():
    """Display one horse's profile, past expenses, and total cost."""
    target = input("Enter horse name: ")
    found = False
    for horse in horses:
        if horse["name"].lower() == target.lower():
            found = True
            print("Name:", horse["name"], "| Breed:", horse["breed_workload"], "| Meds:", horse["medicine_notes"], "| Last:", horse["last_checkup"], "| Next:", horse["next_appointment"])
    if not found:
        print("Horse not found.")
        return

    total = 0
    for exp in expenses:
        if exp["horse_name"].lower() == target.lower():
            print(exp["date"], "|", exp["expense_type"], "| $" + exp["amount"])
            total = total + float(exp["amount"])
    print("Total Spent: $" + str(round(total, 2)))
# List horses with upcoming appointments before a user-entered date
def upcoming_appointments():
    """Print horses whose next appointment is earlier that a given date."""
    cutoff = input("Show appointments before date (YYYY-MM-DD): ")
    found = False
    for horse in horses:
        if horse["next_appointment"] < cutoff:
             print(horse["name"], "- Next Appt:", horse["next_appointment"])
             found = True
    if not found:
        print("No horses due before that date.")
# Calculate total maintenance expenses across all horses
def barn_total():
    """Sum all recorded expense amounts across the entire barn."""
    total = 0
    for exp in expenses:
        total = total + float(exp["amount"])
    print("Total Barn Expenses: $" + str(round(total, 2)))

# Run the main loop until the user saves and exits
def main():
    """Load data and run the interactive numbered menu until exit."""
    load_data()
    while True:
        print("\n=== The Barn Track ===")
        print("1. View All Horses")
        print("2. View One Horse & Cost History")
        print("3. Add New Horse")
        print("4. Update Horse Care")
        print("5. Add Expense")
        print("6. Upcoming Appointments Before Date")
        print("7. Barn Total Expenses")
        print("8. Save and Exit")
        choice = input("Choose an option (1-8):")

        if choice == "1":
            view_horses()
        elif choice == "2":
            view_one_horse()
        elif choice == "3":
            add_horse()
        elif choice == "4":
            update_care()
        elif choice == "5":
            add_expense()
        elif choice == "6":
            upcoming_appointments()
        elif choice == "7":
            barn_total()
        elif choice == "8":
            save_data()
            print("Saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-8.")

main()


































































































