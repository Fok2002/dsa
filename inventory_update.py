def inventory_update(current_inventory, new_inventory):
    inventory = {}

    for quantity, item in current_inventory:
        inventory[item] = inventory.get(item, 0) + quantity

    for quantity, item in new_inventory:
        inventory[item] = inventory.get(item, 0) + quantity

    return [[quantity, item] for item, quantity in sorted(inventory.items())]


current = [[21, "Bowling Ball"], [2, "Dirty Sock"], [1, "Hair Pin"]]
new = [[1, "Hair Pin"], [1, "Half-Eaten Apple"], [1, "Bowling Ball"]]
print(inventory_update(current, new))
