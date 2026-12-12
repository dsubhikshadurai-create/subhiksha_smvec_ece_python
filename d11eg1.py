class Employee:
    def __init__(self,id,name,salary,rating):
        self.id=id
        self.name=name
        self.salary=salary
        self.rating=rating
    def calculate_bonus(self):
        if self.rating==5:
            return self.salary*0.20
        elif self.rating==4:
            return self.salary*0.15
        elif self.rating==3:
            return self.salary*0.1
        else:
            return 0
        
    def display(self):
        bonus=self.calculate_bonus()
        final_bonus=self.salary+bonus
        print("Employee id:",self.id)
        print("Employee name:",self.name)
        print("Basic salary:",self.salary)
        print("Performance rating:",self.rating)
        print("Bonus:",bonus)
        print("Final salary:",final_bonus)
e=Employee(101,"Subhi" ,50000,4)
e.display()
        
    
