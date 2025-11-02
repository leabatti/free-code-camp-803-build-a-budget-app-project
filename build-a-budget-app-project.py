** start of main.py **

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({"amount": -amount, "description": description})
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        # withdrawal from self with appropriate description
        self.ledger.append({"amount": -amount, "description": f"Transfer to {category.name}"})
        # deposit to target with appropriate description
        category.ledger.append({"amount": amount, "description": f"Transfer from {self.name}"})
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f"{self.name}".center(30, "*")
        lines = [title]
        for item in self.ledger:
            desc = item["description"][:23]
            amt = f"{item['amount']:.2f}"
            amt = amt.rjust(7)
            lines.append(f"{desc.ljust(23)}{amt}")
        lines.append(f"Total: {self.get_balance():.2f}")
        return "\n".join(lines)


def create_spend_chart(categories):
    # Calculate total spent per category
    spent = []
    for category in categories:
        total = sum(-item["amount"] for item in category.ledger if item["amount"] < 0)
        spent.append(total)
    total_spent = sum(spent)

    # Calculate percentage spent per category, rounded down to nearest 10
    percentages = [int((s / total_spent) * 100) // 10 * 10 for s in spent]

    # Build chart header
    lines = ["Percentage spent by category"]
    for level in range(100, -1, -10):
        line = str(level).rjust(3) + "|"
        for p in percentages:
            line += " o " if p >= level else "   "
        line += " "
        lines.append(line)

    # Add divider line
    lines.append("    " + "-" * (3 * len(categories) + 1))

    # Build vertical category names
    max_len = max(len(c.name) for c in categories)
    names = [c.name.ljust(max_len) for c in categories]
    for i in range(max_len):
        line = "     " + "  ".join(name[i] for name in names) + "  "
        lines.append(line)

    # Return full chart as string
    return "\n".join(lines)


# Create categories
food = Category("Food")
clothing = Category("Clothing")
entertainment = Category("Entertainment")

# Food transactions
food.deposit(1000, "deposit")
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")
food.transfer(50, clothing)

# Clothing transactions
clothing.withdraw(23.44, "pants")
clothing.withdraw(18.22, "blouse")

# Entertainment transactions
entertainment.deposit(500, "deposit for fun")
entertainment.withdraw(12.05, "cinema")
entertainment.withdraw(24.55, "meeting")
entertainment.transfer(120, clothing)

# Print category ledgers
print(food)
print(clothing)
print(entertainment)

# Print spend chart
print(create_spend_chart([food, clothing, entertainment]))


** end of main.py **

