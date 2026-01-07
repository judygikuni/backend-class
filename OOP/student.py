
# class Student:
#     name="Judy"
#     age = 23
#     country = "Ethiopia"
#     school = "AkiraChix"

class Student:
    school ="AkiraChix"
    def __init__(self,first_name,second_name,age,country):
        self.first_name = first_name
        self.second_name = second_name
        self.age = age
        self.country = country
        self.year = 2025 - age
        self.scores=[]
        
    def greet_student(self):
        return f"Hello {self.first_name}, welcome to {self.school}"
    def initials(self):
        return self.first_name[0] + self.second_name[0]
    
    def add_score(self,score):
        self.scores.append(score)
        return f"Your total is {sum(self.scores)}"
    
    def add_scores(self,score):
        self.scores.append(score)
        total=0
        for x in self.scores:
            total+=x
        return f"Your new score total score is {total}"
    

