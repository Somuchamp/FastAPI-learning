# from pydantic import BaseModel

# class Employee(BaseModel):
#     id: int
#     name: str
#     department: str

# employee = Employee(
#     id=2,
#     name="Amit",
#     department="Marketing"
# )

# print(employee.id)
# print(employee.name)
# print(employee.department)

emp = {
    "id": 2,
    "name": "Amit",
    "department": "SEO"
}

update_data = {
    "department": "Marketing"
}

emp.update(update_data)

print(emp)