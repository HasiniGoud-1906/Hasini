class faculty:
    def a(self):
        return"stmarys faculties"
class student(faculty):
    def b(self):
        return"stmarys students"
class parent:
    def c(self):
        return"parents"
class child(faculty,parent):
    def d(self):
        return"childrens"
e=student()
f=child()
print(e.a())
print(e.b())
print(f.a())
print(f.c())
print(f.d())
