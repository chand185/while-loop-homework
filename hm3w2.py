while True:
    inches =float(input("enter inches(negative value to stop):"))
    if inches <0:
        print("program stopped.")
        break

    centimeters=inches *2.54
    print(inches,"inches=",centimeters,"centimeters")
