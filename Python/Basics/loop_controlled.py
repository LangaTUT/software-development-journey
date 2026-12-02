# Loop control statements = change a loop execution from its normal sequence.

# break = used to terminate the loop entirely
# continue = used to skip to the next iteration of the loop
# pass = does nothing, acts as a placeholder

##########BREAK##########
while True:
    name = input("Enter your name: ")
    if name != "":
        break

#########CONTINUE##########
phone_number = "0799-123-456"

for i in phone_number:
    if i == "-":
        continue
    print(i, end="")

#########PASS##########
for i in range(1, 21):
    if i == 13:
        pass
    else:
        print(i)