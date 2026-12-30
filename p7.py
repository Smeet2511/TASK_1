print("area of rectangle")  
print("area of circle")
print("area of triangle")

choice=int(input("Enter your choice: "))
if choice==1:
    length=int(input("Enter the length of rectangle: "))
    breadth=int(input("Enter the breadth of rectangle: "))
    area=length*breadth
    print("The area of rectangle is:", area)
elif choice==2:
    radius=int(input("Enter the radius of circle: "))
    area=3.14*radius**2
    print("The area of circle is:", area)
elif choice==3:
    base=int(input("Enter the base of triangle: "))
    height=int(input("Enter the height of triangle: "))
    area=0.5*base*height
    print("The area of triangle is:", area)
else:
    print("Invalid choice")