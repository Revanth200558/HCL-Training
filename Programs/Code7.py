print("Monitor customer data usage")
d1 = float(input("Enter the Data Usage Limit (in GB): "))
d2 = float(input("Enter the Data Used (in GB): "))
d3 = d1 - d2
if d2 >= d1:
    print("You have exceeded your data limit.")
else:
    print("Data left:", d3, "GB")