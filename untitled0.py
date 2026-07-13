def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def multiply(a,b):
  return a*b
def divide(a,b):
  if b==0:
    return "Infinity"
  else:
    return a/b
def power(a,b):
    result = 1
    for i in range(b):
        result *= a
    return result
def calculate():
  choice = input("What action do you want to perform (Add/Subtract/Multiply/Divide/Power): ")
  choice = choice.capitalize()
  match choice:
    case "Add":
      a = float(input("Enter First Value: "))
      b = float(input("Enter Second Value: "))
      print("Result is", add(a,b))
    case "Subtract":
      a = float(input("Enter First Value: "))
      b = float(input("Enter Second Value: "))
      print("Result is", subtract(a,b))
    case "Multiply":
      a = float(input("Enter First Value: "))
      b = float(input("Enter Second Value: "))
      print("Result is", multiply(a,b))
    case "Divide":
      a = float(input("Enter First Value: "))
      b = float(input("Enter Second Value: "))
      print("Result is", divide(a,b))
    case "Power":
      a = float(input("Enter Value: "))
      b = int(input("Raised to Power: "))
      print("Result is", power(a,b))
    case _:
      print("Invalid Choice.")
calculate()