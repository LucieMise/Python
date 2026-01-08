#Exercise
#   Q1
'''
Create 3 variables to store street, city and country,now create address variable to store entire address. 
Use two ways of creating this variable, one using + operator and the other using f-string. 
Now Print the address in such a way that the street,city and country prints in a separate line
'''

street = ' Waiyaki way'
city = 'Nairobi'
country ='Kenya'
address = street + '\n' + city + '\n' + country
# option 1:concatination
address_concatinated = street + ' ' + city +' ' + country
print("concatenated  string : " + address_concatinated)

# option 2:f-string
address_fstring = f'{street} {city} {country}'
print("f-string :" +address_fstring )
#Now Print the address in such a way that the street,city and country prints in a separate line
print(address)



#Q2
'''
Create a variable to store the string "Earth revolves around the sun"
i. Print "revolves" using slice operator
ii. Print "sun" using negative index
'''

orbit = "Earth revolves around the sun"
# i. Print "revolves" using slice operator
print(orbit[5:14])

# ii. Print "sun" using negative index
print(orbit[-3:])


# Q3
'''
Create two variables to store how many fruits and vegetables you eat in a day. Now Print "I eat x veggies and y fruits daily" where x and y presents vegetables and fruits that you eat everyday. 
Use python f string for this.
'''
fruits =10
veggies = 5
print( f"I eat {veggies} veggies and {fruits} fruits daily")

#Q4

'''
I have a string variable called s='maine 200 banana khaye'. This of course is a wrong statement, the correct statement is 'maine 10 samosa khaye'. Replace incorrect words in original strong with new ones and print the new string. Also try to do this in one line.
Solution
'''
s = 'maine 200 banana khaye'
s=s.replace("200",'10').replace("banana",'samosa')
print(s)