import math
#Find area of a Rectangle
# formulae:      area = length*breadth;

# length=15
# breadth=5
# area=length*breadth
# print('Area:',area)

# Taking input from keyboard
# length=int(input('Enter Length:'))
# breadth=int(input('Enter Breadth:'))
# area=length*breadth
# print('Area:',area)

# Area of a right angle Triangle

# formulae : area=(base*height)/2
# base=int(input('Enter Base:'))
# height=int(input('Enter Height:'))
# area=(base*height)/2
# print('Area of Triangle:',area)

# Find Area of Trapezium
# area=1/2*(a+b)*h

# a=int(input("Enter first number a:"))
# b=int(input("Enter second number b:"))
# h=int(input("Enter third number h:"))
# area=1/2*(a+b)*h
# print('Area of Trapezium:',area)

# Find Area of Circle
# Formulae : pi*r*r   (pi=3.14159)
# r=int(input("Enter radius: "))
# area=math.pi*r*r
# print("Area of circle is ",area)

# convert Km to miles
# # formulae : miles =0.621371*km
# Kilometer=int(input("Enter Kilometers: "))
# miles=0.621371 * Kilometer
# print('Miles:',miles)

# Calculate displacement
# formulae: d=(v*v-u*u)/(2*a) (Note:v>u)
# ( where u=starting velocity, v= final velocity,a=acceleration,d=displacement)
# u=int(input('Enter starting velocity:'))
# v=int(input('Enter  final velocity:'))
# a=int(input('Enter acceleration:'))
# d=(v*v-u*u)/(2*a)
# print('Displacement:',d)

# Find surface area of cuboid
# l=int(input('Enter length:'))
# b=int(input('Enter base:'))
# h=int(input('Enter height:'))
# area=2*(l*h+l*b+b*h)
# print('Area:',area)

# Finding roots of Quadratic equation
# ax^2+bx+c=0
a=int(input('Enter value of a:'))
b=int(input('Enter value of b:'))
c=int(input('Enter value of c:'))
r1=(-b+math.sqrt(b**2-4*a*c))/(2*a)
r2=(-b-math.sqrt(b**2-4*a*c))/(2*a)
print('Roots are:',r1,'and',r2)