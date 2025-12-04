import functions

employee = []
departments = []
file = "employee.csv"
file_departments = "departments.csv"

try:
    functions.csv_imple.read(employee,file)
    functions.csv_imple.read(departments,file_departments)
except FileNotFoundError:
    functions.csv_imple.write(employee,file,["id","name","department","salary"])
    functions.csv_imple.write(departments,file_departments,["name"])

while True:
    try: 
        system = int(input("1 - Add an employee\n2 - Search by department\n3 - Update the salaries\n4 - Fire an employee\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value\n")
        else:
            if system == 1:
                name = input("Enter the employee's name: ").lower()
                department = input("Enter the employee's department: ").lower()
                while True:
                    salary = float(input("Enter the employee's salary: "))
                    if salary < 0:
                        print("Enter a valid value\n")
                    else:
                        break
                functions.employees.add(employee,departments,name,department,salary)
            elif system == 2:
                if functions.verification.not_empthy(employee):
                    for i in range(len(departments)):
                        print(f"- {departments[i]["name"]}")
                    department = input("Enter the department to view the employees: ").lower()
                    functions.employees.show_departments(employee,department)
            elif system == 3:
                if functions.verification.not_empthy(employee):
                    functions.employees.show(employee)
                    id = input("Enter the id the person you want to fire: ")
                    search,i = functions.verification.search(employee,"id",id)
                    if search:
                        while True:
                            salary = float(input("Enter the employee's new salary: "))
                            if salary < 0:
                                print("Enter a valid value\n")
                            else:
                                break
                        functions.employees.update(employee,i,salary)
                    else:
                        print(i)
            elif system == 4:
                if functions.verification.not_empthy(employee):
                    functions.employees.show(employee)
                    id = input("Enter the id the person you want to update: ")
                    search,i = functions.verification.search(employee,"id",id)
                    if search:
                        functions.employees.fire(employee,i)
                    else:
                        print(i)
            else:
                functions.csv_imple.write(employee,file,["id","name","department","salary"])
                functions.csv_imple.write(departments,file_departments,["name"])
                break
    except:
        print("Enter a valid value\n")