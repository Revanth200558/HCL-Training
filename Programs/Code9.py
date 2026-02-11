print("Electricity Unit Consumption Check")
C1 = int(input("Enter Unit's consumed in Previous Month: "))
C2 = int(input("Enter Unit's consumed in Current Month: "))
C3 = C2 - C1
if (C3 > 100):
    print("Your Unit's consumption Exceeds")
else:
    print("Your Unit's consumption is within the limit")