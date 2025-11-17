# Control Statements Demo

# 1. Conditional statements
x = 5
if x > 0:
    print("x is positive")
elif x == 0:
    print("x is zero")
else:
    print("x is negative")

# 2. For loop with continue and break
print("\nFor loop demo:")
for i in range(1, 6):
    if i == 3:
        continue   # skip 3
    if i == 5:
        break      # stop loop at 5
    print("i =", i)

# 3. While loop with pass
print("\nWhile loop demo:")
count = 0
while count < 5:
    if count == 2:
        pass       # placeholder, does nothing
    print("count =", count)
    count += 1
