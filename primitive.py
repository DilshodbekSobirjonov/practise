# in Python, variable is named reference!

count = 100
count_type = type(count)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count() # method
result2 = count.numerator # state
print(result1, result2)

print("===== string =====")

course = "AI Python FullStack"
result3 = type(course)
print(f"the type of course: {result3}")
result4 = course.title()
print(f"the result: {result4}")

result5 = course.upper()
print(result5)

print("===== boolean =====")
# functions > type() input() bool() int() str()
y = input("Give your value for y: ")
print("y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# TRUTHY vs FALSY value
# TRUTHY: True 100 -100 "MIT"
# FALSY: False 0 "" None

test_falsy = "" or False or None or 0
print("test_falsy:", bool(test_falsy))

test_truthy = "MIT"
print("test_truthy:", bool(test_truthy))
