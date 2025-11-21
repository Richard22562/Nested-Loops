Lower=int(input("Enter lower number here:"))
Upper=int(input("Enter higher number here:"))
print(f"Prime numbers between {Lower} and {Upper} are")
for number in range(Lower,Upper+1):
    if number>1:
        for i in range(2,number):
            if number % i==0:
                break
        else:
            print(number)