from pydantic import BaseModel

class Employee(BaseModel):
    id: int
    name: str
    department: str

employee = Employee(
    id=2,
    name="Amit",
    department="Marketing"
)

print(employee.id)
print(employee.name)
print(employee.department)