from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

class Employee(BaseModel):
    id: int
    name: str
    department: str

class EmployeeUpdate(BaseModel):
    name: str | None = None
    department: str | None = None
    
employees =[
    {"id":1,"name":"Soumyadeep","Department":"AI"},
    {"id":2,"name":"Surya","Department":"Design"},
    {"id":3,"name":"Mohit","Department":"AI"}
]




@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}


@app.get("/employees")
def get_employees(department:str=None):
    if department:
        return [
            employee for employee in employees
            if employee["Department"]==department
        ]
    return employees

@app.get("/employees/{employee_id}")
def get_employee_id(employee_id:int):
    for employee in employees:
        if(employee["id"] == employee_id):
            return employee
        
    raise HTTPException(
        status_code=404,
        detail="Employee not Found"
    )

    
@app.post("/employees",status_code=201)
def create_employee(employee:Employee):
    for emp in employees:
        if emp["id"] == employee.id:
            raise HTTPException(
                status_code=409,
                detail="Employee ID already exists"
            )   
    employees.append(employee.model_dump())
     
    return{
        "message":"Employee created successfully",
        "employee":employee
    }
    # model_dump() converts the Pydantic object into a Python dictionary.
#     Employee(id=4, name='Rohit', department='Marketing')

# employee.model_dump()

# Python dictionary{
#     "id": 4,
#     "name": "Rohit",
#     "department": "Marketing"
# }
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):

    for index, emp in enumerate(employees):

        if emp["id"] == employee_id:

            if employee.id != employee_id:
                raise HTTPException(
                    status_code=400,
                    detail="Employee ID cannot be changed"
                )

            employees[index] = employee.model_dump()

            return {
                "message": "Employee updated successfully",
                "employee": employees[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@app.patch("/employees/{employee_id}")
def partial_update(employee_id: int, employee: EmployeeUpdate):

    for index, emp in enumerate(employees):

        if emp["id"] == employee_id:

            update_data = employee.model_dump(
                exclude_unset=True,
                exclude_none=True
            )

            employees[index].update(update_data)

            return employees[index]

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )                


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for index, emp in enumerate(employees):

        if emp["id"] == employee_id:

            employees.pop(index)

            return {
                "message": "Employee deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )                   