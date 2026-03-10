'''
Q1
Write a function called calculate_area that takes base and height as an input and returns and area of a triangle. 
Equation of an area of a triangle is,
area = (1/2)*base*height
'''

from doctest import Example


def calculate_area(base, height):
    area = 0.5 * base * height
    return area

print(calculate_area(5, 10))


'''
Q2:
Modify above function to take third parameter shape type. It can be either "triangle" or "rectangle". 
Based on shape type it will calculate area. Equation of rectangle's area is,
'''

def calculate_area_shape(base, height, shape_type='triangle'):
    if shape_type == "rectangle":
        area = base * height
    else:
        area = 0.5 * base * height 

    return area

print(calculate_area_shape(5, 10)) # triangle (default) → 25.0               
# print(calculate_area(10, 5, "triangle"))     # 25.0
# print(calculate_area(10, 5, "rectangle"))    # 50


'''
Q3:
Write a function called print_pattern that takes integer number as an argument 
and prints following pattern if input number is 3,
*
**
***
'''

def print_pattern(n=5):
    for i in range(1, n+1):
        print('*' * i)

print_pattern()

#Best practice 1 : Writing function that does one thing well.

  #Example 1: 
#not formatted
def process_data(data):
    data = open('data.txt').read()
    cleaned_data = data.strip().split('\n')
    print(cleaned_data)


# formatted
def read_data(file_path):
    with open(file_path, 'r') as file:
        return file.read()
    
def clean_data(data):
    return data.strip().split('\n')

def process_data(file_path):
    data = read_data(file_path)
    cleaned_data = clean_data(data)
    print(cleaned_data)
