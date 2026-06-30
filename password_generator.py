#                          **Password Generator**

# Project : Password Generator
# Author : Abhay Chauhan
# Language: Python 3

# Concepts Practiced:
# - Functions
# - Lists and Strings
# - Loops
# - User Input Validation
# - Random Module
# - Algorithm Design


# Random module to select a random password
import random 


# Strings to give random a choice to choose from
special_characters = "@&#!$%"
numbers = "1234567890"
characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
select_from = "abcdefghijklmnopqrstuvwxyz"

def main():
# Empty list to store the password
    password = []

# Loop runs untill user gets the password
    while True:

        # Try and except to handle the error
        try:
            # Asking users demand        
            pass_size = int(input("Enter how long you want your password : "))

        except ValueError:
            print("Enter the size in numbers only.")
            continue

        if pass_size<7:
            print("Password too short...")
            print("Try a longer password")
            continue

        else:
        # Choosing Uppercase letters
            def ch_fn():
                character_choice = input("You want your password to contain uppercase letters?(y/n) ")

                if character_choice.lower() == "y":
                    for _ in range(1,3):
                        up_ch = random.choice(characters)
                        password.append(up_ch)

                elif character_choice.lower()  == "n":
                    pass

                else:
                    print("please select y/n") 
                    ch_fn()
            ch_fn()        
                    
        # Choosing numbers
            def num_fn():
                num_choice = input("You want your password to contain numbers?(y/n) ")  

                if num_choice.lower() == "y":
                    for _ in range(1,3):
                        num = random.choice(numbers)
                        password.append(num)

                elif num_choice.lower()  == "n":
                    pass

                else:
                    print("please select y/n") 
                    num_fn()
            num_fn()        

        # Choosing special characters
            def sp_fn():
                sp_ch_choice = input("You want your password to contain special characters?(y/n) ")
                    
                if sp_ch_choice.lower() == "y":

                    for _ in range(1,pass_size//3):
                        sp_ch = random.choice(special_characters)
                        password.append(sp_ch)

                elif sp_ch_choice.lower() == "n":
                    pass

                else:
                    print("please select y/n") 
                    sp_fn()
            sp_fn()           

        # Building rest of the password    

            # Some characters are already added so we subtract them from total length
            for _ in range(pass_size-len(password)):    
                selection = random.choice(select_from)
                password.append(selection)    
            break

        
# Shuffling the list so that number and special character don't come in the starting evrytime
    random.shuffle(password)

# Converting list into string and finally printing the password
    final_pass = "".join(password)
    print(f"Here is your password : {final_pass}")

# Calling the function main()
if __name__ == "__main__":
    main()

# Asking user if they want another password    
while True:
    reselect = input("Do you want to choose another password?(y/n) ")
    if reselect.lower() == "y":
        main()

    elif reselect.lower() == "n":
        print("Thanks for using password generator..")
        break
    else:
        print("Please select y or n")
