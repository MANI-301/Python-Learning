class Employee:
    empid = 0
    def __init__(self,name,age,des):
        self.name =name
        self.age =age
        self.des = des
        Employee.empid +=1
    def getEmpDetails(self):
        print("employee id ", Employee.empid)
        print("employee name" ,self.name)
        print("emp[loyee age", self.age)
        print("employee destination", self.des)

class Developer(Employee):
    def __init__(self,name,age,des,resp):
        super().__init__(name,age,des)
        self.resp = resp
    def getEmpDetails(self):
        super().getEmpDetails
        print("Roles and Responsibilities",self.resp)
    
e = Employee("mani",22,"developer")
e.getEmpDetails()
e1 = Developer("john",25,"developer","Sofware Delivery")
e1.getEmpDetails()
