# Check Leap Year
year = int(input("Enter Year: "))
if (year % 4 ==0 & year % 100 !=0) or (year % 400 == 0):
    print("Leap Yr")
else:
    print("Not a Leap Yr")