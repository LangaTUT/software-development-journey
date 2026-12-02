# for loop = a statement that will execute it's block of code 
#            a limited amount of times
# 
#            while loop = unlimited
#            for loop = limited

for i in range(10):
    print(i)

# ############OR############
for i in range(50, 100, 2):
    print(i)

# ############OR############
for i in "Python":
    print(i)

# ############OR############
import time
for i in range(10,0,-1):
    print(i)
    time.sleep(1)
    print("Happy New Year!")