# num = input("Enter a number: ")
# num = int(num)

# if num%2==0:
#     print("Number is even")
# else: #control statement
#     print("Number is odd") 


#EXERCISE
'''
Q1:
Using following list of cities per country,
india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]
'''
#1. Write a program that asks user to enter a city name and it should tell which country the city belongs to
city_name = input("Enter a city name: ").lower()
country = '' 
india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]

if city_name in india:
    country = "India"
elif city_name in pakistan:
    country = "Pakistan"
elif city_name in bangladesh:
    country = "Bangladesh"
else:
   country = "No country for that city"

print(country)

#2. Write a program that asks user to enter two cities and it tells you if they both are in same country or not. For example if I enter mumbai and chennai, it will print "Both cities are in India" but if I enter mumbai and dhaka it should print "They don't belong to same country"

city_1 = input("Enter a city name: ").lower()
city_2= input("Enter a city name: ").lower()

if city_1 and city_2 in india:
    print("Both cities are in India")
elif city_1 and city_2 in pakistan:
    print("Both cities are in Pakistan")
elif city_1 and city_2 in bangladesh:
    print("Both cities are in Banglades")
else:
    print("They don't belong to same country")

'''
Q2:
Write a python program that can tell you if your sugar is normal or not. Normal fasting level sugar range is 80 to 100.
Ask user to enter his fasting sugar level
If it is below 80 to 100 range then print that sugar is low
If it is above 100 then print that it is high otherwise print that it is normal
'''

sugar_level=input("Enter your fastig sugar level:")

if sugar_level < '80' :
    print('sugar is low')
elif sugar_level > '100':
    print('sugar is high')
else:
    print('sugar is Normal')