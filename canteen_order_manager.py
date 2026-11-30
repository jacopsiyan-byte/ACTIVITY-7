orders = []
for i in range(1, 6):
    orders.append(input(f"Enter Order {i}: "))

print("Original Orders:", orders)
orders.append(input("Enter additional order: "))

print("Updated Orders:", orders)
orders.insert(0, input("Enter priority order: "))
print("Updated Orders:", orders)


search_item = input("Search for an order: ")
if search_item in orders:
    print("Number of Occurrences:", orders.count(search_item))
    print("First Index:", orders.index(search_item))
else:
    print("Order not found.")

cancel_item = input("Enter order to cancel: ")
if cancel_item in orders:
    orders.remove(cancel_item)
print("Updated Orders:")
print(orders)

removed_last = orders.pop()
print("\nLast Order Removed:", removed_last)

orders.sort()
print("\n== FINAL ORDER REPORT =====")
print("Orders:", orders)
print("Total Remaining Orders:", len(orders))