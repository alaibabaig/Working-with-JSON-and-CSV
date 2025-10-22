import json
import csv

# --- Part A – JSON ---

students = [
    {"name": "Alaiba", "age": 21, "marks": 85},
    {"name": "Amna", "age": 19, "marks": 65},
    {"name": "Rida", "age": 22, "marks": 90},
]

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)


with open("students.json", "r") as f:
    loaded_students = json.load(f)

print("Students with marks > 70:")
for student in loaded_students:
    if student["marks"] > 70:
        print(student)

json_string = json.dumps([s for s in loaded_students if s["marks"] > 70], indent=4)
print("\nJSON string of students with marks > 70:\n", json_string)

# --- Part B – CSV ---

products = [
    {"id": 1, "name": "Smart Watch", "price": 10000, "quantity": 5},
    {"id": 2, "name": "Airpods", "price": 3000, "quantity": 10},
    {"id": 3, "name": "power Bank", "price": 1500, "quantity": 3},
]

csv_file_path = "products.csv"

with open(csv_file_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "quantity"])
    writer.writeheader()
    writer.writerows(products)

total_value = 0
products_price_gt_500 = []

with open(csv_file_path, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])
        total_value += price * quantity
        if price > 500:
            products_price_gt_500.append(row)

print(f"\nTotal value of all products: {total_value}")
print("Products with price > 500:")
for product in products_price_gt_500:
    print(product)


new_product = {"id": 4, "name": "Monitor", "price": 300, "quantity": 4}
with open(csv_file_path, "a", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "quantity"])
    writer.writerow(new_product)

# --- Part C – Integration Task ---

users_csv_path = "users.csv"
users_data = [
    {"name": "Rehman", "email": "rehmn@example.com", "age": 25},
    {"name": "Ahmed", "email": "ahmed@example.com", "age": 17},
    {"name": "faiz", "email": "faiz@example.com", "age": 30},
]

with open(users_csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "email", "age"])
    writer.writeheader()
    writer.writerows(users_data)

filtered_users = []
with open(users_csv_path, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["age"]) > 18:
            filtered_users.append(row)

with open("users.json", "w") as f:
    json.dump(filtered_users, f, indent=4)

print("\nUsers with age > 18 written to users.json:")
for user in filtered_users:
    print(user)
