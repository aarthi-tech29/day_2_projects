# Step 1: Initial inventory
inventory = {"laptop": 10, "mouse": 25, "keyboard": 15}

# Step 2: Add a new item
inventory["monitor"] = 5

# Step 3: Update stock
inventory["laptop"] -= 2  # Sold 2 laptops
inventory["mouse"] += 10  # Received 10 more mice

# Step 4: Check stock of specific items
if inventory.get("keyboard", 0) > 0:
    print("Keyboard is in stock")
else:
    print("Keyboard is out of stock")

if "monitor" in inventory:
    print(f"Monitor stock: {inventory['monitor']} units")

# Step 5: Print the full inventory
print("\nCurrent Inventory:")
for item, stock in inventory.items():
    print(f"{item}: {stock} units")
