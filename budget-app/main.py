class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    
    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})
    
    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False
    
    def get_balance(self):
        balance = 0
        for item in self.ledger:
            balance += item["amount"]
        return balance
    
    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False
    
    def check_funds(self, amount):
        return amount <= self.get_balance()
    
    def __str__(self):
        # Title line - exactly 30 characters with name centered between asterisks
        title = self.name
        stars_count = 30 - len(title)
        left_stars = stars_count // 2
        right_stars = stars_count - left_stars
        output = '*' * left_stars + title + '*' * right_stars + '\n'
        
        # Ledger entries
        for item in self.ledger:
            description = item["description"][:23]
            amount_str = f"{item['amount']:.2f}"
            if len(amount_str) > 7:
                amount_str = amount_str[:7]
            output += f"{description:<23}{amount_str:>7}\n"
        
        # Total line
        total = self.get_balance()
        output += f"Total: {total:.2f}"
        
        return output


def create_spend_chart(categories):
    # Calculate total withdrawals for each category
    withdrawals = []
    total_withdrawals = 0
    
    for category in categories:
        category_withdrawals = 0
        for item in category.ledger:
            if item["amount"] < 0:
                category_withdrawals += abs(item["amount"])
        withdrawals.append(category_withdrawals)
        total_withdrawals += category_withdrawals
    
    # Calculate percentages (rounded down to nearest 10)
    if total_withdrawals > 0:
        percentages = [int((w / total_withdrawals * 100) // 10) * 10 for w in withdrawals]
    else:
        percentages = [0] * len(categories)
    
    # Build the chart
    chart = "Percentage spent by category\n"
    
    # Y-axis from 100 to 0
    for i in range(100, -1, -10):
        chart += f"{i:>3}|"
        for percentage in percentages:
            if percentage >= i:
                chart += " o "
            else:
                chart += "   "
        chart += " \n"
    
    # Horizontal line
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    # Category names vertically
    names = [category.name for category in categories]
    max_name_length = max(len(name) for name in names)
    
    for i in range(max_name_length):
        chart += "    "
        for name in names:
            if i < len(name):
                chart += f" {name[i]} "
            else:
                chart += "   "
        if i < max_name_length - 1:
            chart += " \n"
        else:
            chart += " "
    
    return chart


# Test the implementation
if __name__ == "__main__":
    food = Category('Food')
    food.deposit(1000, 'initial deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant and more food for dessert')
    clothing = Category('Clothing')
    food.transfer(50, clothing)
    print(food)
    print("\n" + "="*30 + "\n")
    
    # Test create_spend_chart with the example from the instructions
    print(create_spend_chart([food, clothing]))