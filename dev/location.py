lat1 = float(input("Enter current latitude: "))
lon1 = float(input("Enter current longitude: "))
location1 = (lat1, lon1)
print("\nCurrent Location:")
print("Latitude:", location1[0])
print("Longitude:", location1[1])
try:
    location1[0] = 0
except TypeError as e:
    print("\nModification not allowed:", e)
print("\nEnter new location:")
lat2 = float(input("Enter new latitude: "))
lon2 = float(input("Enter new longitude: "))
location2 = (lat2, lon2)
print("\nComparing Locations...")
if location1 == location2:
    print("Vehicle has not moved.")
else:
    print("Vehicle has moved.")
