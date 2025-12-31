try:
    print(x)
except NameError:
    print("Variable x is not defined")
except :
    print("An exception occured")
    
    
    
    # OR
    
try:
    print(x)
except:
    print("Something went wrong")  # this statement is printed whether there is exception or not
finally:
    print("The 'try except' is finished")  # This statement is aalways printed after 
    
    
    # OR
    
try:
    print(x)
except NameError:
    print("Variable x is not defined")  # this is printed when x is not defined
else:
    print("Everything went wrong")  # this is printed when x is 
    
    
# EXAMPLE

x = -1

if x < 0:
    raise Exception ("Sorry, no numbers below zero")