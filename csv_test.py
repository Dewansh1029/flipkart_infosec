import pandas as pd

# Define test cases
data = [
    {"name": "Bob", "email": None, "phone": None, "pin_code": None, "address": None},                  # False
    {"name": "Bob Smith", "email": "bob@example.com", "phone": None, "pin_code": None, "address": None},  # True
    {"name": None, "email": "bob@example.com", "phone": None, "pin_code": None, "address": None},      # False
    {"name": None, "email": None, "phone": "9876543210", "pin_code": None, "address": None},           # True
    {"name": None, "email": None, "phone": None, "pin_code": "560001", "address": None},               # False
    {"name": None, "email": "a@b.com", "phone": None, "pin_code": "560001", "address": "123 MG Road, City"}, # True
]

df = pd.DataFrame(data)
df.to_csv("pii_test_cases.csv", index=False)
print("Test CSV created: pii_test_cases.csv")
