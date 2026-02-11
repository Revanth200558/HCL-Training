print("Automate student result processing")
Name = input("Enter your name: ")
Reg_No = int(input("Enter your registration number: "))
N1 = int(input("Enter your Marks in Science: "))
N2 = int(input("Enter your Marks in Mathematics: "))
N3 = int(input("Enter your Marks in English: "))
Total_Marks = N1 + N2 + N3
Average_Marks = Total_Marks / 3
print("Name:", Name)
print("Registration Number:", Reg_No)
print("Total Marks:", Total_Marks)
print("Average Marks:", Average_Marks)