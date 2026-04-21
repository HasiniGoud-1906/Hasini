class Student:
    def __init__(self,attendance,b_strength,g_strength,section):
        self.attendance=attendance
        self.b_strength=b_strength
        self.g_strength=g_strength
        self.section=section
    def sem1(self):
        return("completed")
    def sem2(self):
        return("ongoing")
aiml_c=Student("50%","30%","20%","c")
aiml_b=Student("60%","40%","20%","b")
print(aiml_c.attendance)
print(aiml_c.b_strength)
print(aiml_c.g_strength)
print(aiml_c.section)
print(aiml_c.sem1())
print(aiml_c.sem2())
print(aiml_b.attendance)
print(aiml_b.b_strength)
print(aiml_b.g_strength)
print(aiml_b.section)
print(aiml_b.sem1())
print(aiml_b.sem2())
