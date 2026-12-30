smallest = None
largest = None
while True
    num = input ("Enter a number (or press Enter to stop):")

    if num == "":
         break
         num = float(num)
    if smallest is None or num < smallest:
            smallest = num
    if largest is None or num > largest :
            largest = num
    if smallest is None:
            print("No numbers entered")
    else:
            print("Smallest number :",smallest)
            print("Largest number :",largest)



