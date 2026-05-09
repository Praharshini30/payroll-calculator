# Simple Payroll Calculator
# Topics: Lists, Loops, Functions, If/Else (Same topics as before)

# --- 1. Setup Data ---
# Parallel lists: Index 0 in 'names' matches Index 0 in 'rates'.
employee_names = ["Alice", "Bob", "Charlie", "David", "Eve"]
hourly_rates = [500, 300, 450, 600, 350] # Rates in Rs per hour

# Payroll List will store the calculated salaries.
# Example: [ ["Alice", 45, 23750] ]  -> [Name, Hours, Total Pay]
payroll_list = []

# --- 2. Functions ---

def show_employees():
    print("\n--- EMPLOYEE LIST ---")
    # Loop from 0 to the number of employees
    for i in range(len(employee_names)):
        print(i, ".", employee_names[i], "-", hourly_rates[i], "Rs/hr")

def calculate_pay():
    show_employees()
    
    # Get user input
    choice = int(input("\nEnter Employee Number: "))
    
    # Check if choice is valid
    if choice >= 0 and choice < len(employee_names):
        hours = int(input("Enter Hours Worked: "))
        
        # Get details from the lists
        name = employee_names[choice]
        rate = hourly_rates[choice]
        
        # --- Logic: Calculate Salary with Overtime (Module II) ---
        total_pay = 0
        
        if hours > 40:
            # First 40 hours are normal rate
            # Extra hours are 1.5 times the rate
            extra_hours = hours - 40
            overtime_pay = extra_hours * (rate * 1.5)
            normal_pay = 40 * rate
            total_pay = normal_pay + overtime_pay
            print(f" (Includes overtime for {extra_hours} hours)")
        else:
            # No overtime
            total_pay = hours * rate
            
        # Create a list for this entry: [Name, Hours, Calculated Pay]
        # We use int() to remove decimals from overtime calculation
        entry = [name, hours, int(total_pay)]
        
        # Add to payroll list
        payroll_list.append(entry)
        
        print("Salary calculated and added!")
    else:
        print("Invalid employee number.")

def view_report():
    print("\n--- PAYROLL REPORT ---")
    total_expense = 0
    
    if len(payroll_list) == 0:
        print("No records found.")
        return

    # Loop through every processed salary
    for item in payroll_list:
        name = item[0]
        hours = item[1]
        pay = item[2]
        
        # Add to company total
        total_expense = total_expense + pay
        
        print("Employee:", name, "| Hours:", hours, "| Pay:", pay, "Rs")
        
    print("--------------------")
    print("TOTAL COMPANY EXPENSE:", total_expense, "Rs")

def reset_system():
    # Clear the list
    if len(payroll_list) > 0:
        payroll_list.clear()
        print("System reset. All records cleared.")
    else:
        print("System is already empty.")

# --- 3. Main Program Loop ---
while True:
    print("\n1. Calculate Employee Pay")
    print("2. View Payroll Report")
    print("3. Reset System")
    print("4. Exit")
    
    option = input("Choose an option (1-4): ")
    
    if option == "1":
        calculate_pay()
    elif option == "2":
        view_report()
    elif option == "3":
        reset_system()
    elif option == "4":
        print("Exiting Payroll System.")
        break # Exit the loop
    else:
        print("Invalid option.")