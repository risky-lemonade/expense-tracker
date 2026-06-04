import csv

class expenses:
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description
        
    def display(self):
        print(f"Amount: {self.amount} | Category: {self.category} | Description: {self.description}")
        

class Tracker:
    def __init__(self):
    
        self.transactions = []
        
    def add_expense(self, amount, category, description):
        expense = expenses(amount, category, description)
        self.transactions.append(expense)
        
    def view_by_category(self, category):
        for cat in self.transactions:
            if cat.category == category:
                cat.display()
                
    def total(self):
        sum = 0
        for value in self.transactions:
            sum += value.amount
        print(sum)
            
            
    def display_all(self):
        for expense in self.transactions:
            expense.display()
            
            
    def save_to_csv(self, filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["amount", "category", "description"])
        
            for expense in self.transactions:
                writer.writerow([
                    expense.amount,
                    expense.category,
                    expense.description,
                    ])
            
    def read_from_csv(self, filename):
        try:
            with open(filename, "r", newline="") as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    amount, category, description = row
                    expense = expenses(float(amount), category, description)
                    self.transactions.append(expense)
        except (FileNotFoundError, StopIteration):
            pass


tracker = Tracker()
tracker.read_from_csv("expenses.csv")
while True:
    print("welcome to Task Manager!!\n1. Add expense\n2. View all expenses\n3. View by category\n4. View total\n5. Save and exit")
    try:
        option = int(input("Enter your input: "))

        if option == 1:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            tracker.add_expense(amount, category, description)
            print("task added successfully")
        
        elif option == 2:
            tracker.display_all()
        
        elif option == 3:
            category = input("Enter a category:")
            tracker.view_by_category(category)
            
        elif option == 4:
            tracker.total()
        elif option == 5:
            tracker.save_to_csv("expenses.csv")
            print("saving and exiting")
            break
        else:
            print("invalid option!! try again!")

    except ValueError:
        print("Please enter a valid number.\n")
            
        
            
            
            
            
            
