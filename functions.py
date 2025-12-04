import uuid
import csv

class verification:
    def not_empthy(_list):
        if not _list:
            print("There are not employees added\n")
            return False
        else:
            return True
    
    def search(_list,key,value):
        for i in range(len(_list)):
            if _list[i][key] == value:
                return True, i
        return False, "There are not matches\n"
        
class employees:
    def add(_list,department_list,name,department,salary):
        _id = str(uuid.uuid4())[:5]
        _list.append({"id":_id,"name":name,"department":department,"salary":salary})
        for i in range(len(department_list)):
            if department_list[i]["name"] == department:
                print("Sucessfully added\n")
                return
        department_list.append({"name":department})
        print("Sucessfully added\n")

    def show_departments(_list,department):
        for i in range(len(_list)):
            if _list[i]["department"] == department:
                print(f"Id: {_list[i]["id"]} | Name: {_list[i]["name"]} | Department: {_list[i]["department"]} | Salary: {_list[i]["salary"]}")
        print("")

    def show(_list):
        for i in range(len(_list)):
            print(f"Id: {_list[i]["id"]} | Name: {_list[i]["name"]} | Department: {_list[i]["department"]} | Salary: {_list[i]["salary"]}")
        print("")

    def update(_list,i,salary):
        _list[i]["salary"] = salary
        print("Sucessfully updated\n")

    def fire(_list,i):
        _list.pop(i)
        print("Sucessfully removed\n")

class csv_imple:
    def write(_list,file,header):
        with open(file,"w") as writer:
            csv_writer = csv.DictWriter(writer,fieldnames=header,delimiter=",")
            csv_writer.writeheader()
            csv_writer.writerows(_list)
    
    def read(_list,file):
        with open(file,"r") as reader:
            csv_reader = csv.DictReader(reader)
            for i in csv_reader:
                _list.append(i)