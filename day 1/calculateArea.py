# Calculate the area of a circle, triangle, and rectangle from user input

import math

def calculate_circle_area(radius: float) -> float:
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * (radius ** 2)

def calculate_triangle_area(base: float, height: float) -> float:
    if base < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative.")
    return 0.5 * base * height

def calculate_rectangle_area(length: float, width: float) -> float:
    if length < 0 or width < 0:
        raise ValueError("Dimensions cannot be negative.")
    return length * width

def main():
    print("--- Area Calculator ---")
    print("1. Circle")
    print("2. Triangle")
    print("3. Rectangle")
    
    try:
        choice = input("Select a shape (1-3): ").strip()
        
        if choice == '1':
            r = float(input("Enter radius: "))
            area = calculate_circle_area(r)
            print(f"Area of the Circle: {area:.2f}")
            
        elif choice == '2':
            b = float(input("Enter base: "))
            h = float(input("Enter height: "))
            area = calculate_triangle_area(b, h)
            print(f"Area of the Triangle: {area:.2f}")
            
        elif choice == '3':
            l = float(input("Enter length: "))
            w = float(input("Enter width: "))
            area = calculate_rectangle_area(l, w)
            print(f"Area of the Rectangle: {area:.2f}")
            
        else:
            print("Invalid choice! Please select a number from 1 to 3.")
            
    except ValueError as e:
        print(f"Input Error: {e}. Please enter positive numerical values.")

if __name__ == "__main__":
    main()
