pass1 = input("Create a password: ")
P2 = input("Enter your password: ")
count =2
i = 2
while(count>0):
    if(pass1 == P2):
        print("Login Successful")
        break
    else:
        print("Incorrect Password. Try Again,Attempts left:",i)
        P2 = input("Enter your password: ")
        count -= 1
        i -= 1
if(count == 0):
    print("Login Failed. No attempts left.")
        

