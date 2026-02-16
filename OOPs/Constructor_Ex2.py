#user defined with parameter constructor

class emp:
    def __init__(self,empname,empid,empsalary):
        self.empname1=empname
        self.empid1=empid
        self.empsalary1=empsalary

    def empinfo(self):
        print("Employee Name:", self.empname1)
        print("Employee ID:", self.empid1)
        print("Employee Salary:", self.empsalary1)


e=emp("nikita", 101,1800000)
e.empinfo()
e1=emp("pranav", 102,1300000)
e1.empinfo()




