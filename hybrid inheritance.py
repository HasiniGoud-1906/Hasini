class A:
    def method_a(self):
        return"method of A"
class B(A):
    def method_b(self):
        return"method of B"
class C(A):
    def method_c(self):
        return"method of C"
class D(B,C):
    def method_d(self):
        return"method of D"
a=D()
b=C()
c=B()
print(a.method_a())
print(a.method_b())
print(a.method_c())
print(a.method_d())
print(b.method_a())
print(b.method_b())
print(b.method_c())
print(b.method_d())

