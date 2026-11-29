import cmath
def quadratic(a, b, c):
    if a == 0:
        print("This is not a quadratic equation.")
        return
    d = cmath.sqrt(b**2 - 4*a*c)
    x1 = (-b + d) / (2 * a)
    x2 = (-b - d) / (2 * a)
    print(f"The solutions are:\nx1 = {x1}\nx2 = {x2}")
try:
    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))
    quadratic(a, b, c)
