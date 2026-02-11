print("customer bill generation")
I1 = int(input("Enter quantity of item 1: "))
p1 = float(input("Enter price of item 1: "))
I2 = int(input("Enter quantity of item 2: "))
p2 = float(input("Enter price of item 2: "))
I1_cost = I1 * p1
I2_cost = I2 * p2
Total_Cost = (I1 * p1) + (I2 * p2)
print("Cost of item 1:", I1_cost)
print("Cost of item 2:", I2_cost)
print("Total Cost:", Total_Cost)