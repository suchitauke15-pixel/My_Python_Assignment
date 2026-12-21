No = 6
Sum = 0

for i in range(1,No):
    if(No % i == 0):
        Sum = Sum + i

if(Sum == No):
    print("Given Number is Perfect Number")
else:
    print("Given Number is Not Perfect Number")