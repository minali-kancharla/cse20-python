def manage_inventory(inventory, sold_item, removed_index):
    inventory.remove(sold_item)
    removed_item = inventory.pop(removed_index)
    return removed_item, inventory
    
inventory = ["apple", "banana", "orange", "banana", "grape"]
removed = manage_inventory(inventory, "banana", 1)

print(removed)

# Updated inventory: ["apple", "orange", "grape"]
# Returned item: "orange"