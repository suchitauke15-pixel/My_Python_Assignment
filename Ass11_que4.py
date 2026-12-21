print("enter number:")
no = int(input())

rev=0
while (no > 0):
    rev = (rev * 10) + (no % 10)
    no = no // 10
print("Reverse of number is :", rev)