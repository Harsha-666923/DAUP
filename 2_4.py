numerator = float(input("Enter numerator: "))
denominator = float(input("Enter Denominator: "))

try:
    result = numerator/denominator
    print(result)

except ZeroDivisionError:
    print("cant divide by zero")