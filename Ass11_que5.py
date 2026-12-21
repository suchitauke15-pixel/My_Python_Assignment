No =121
temp = No
rev = 0

while (No > 0):
    rev = (rev * 10) + (No % 10)
    No = No // 10

if (temp == rev):
    print("Number is Palindrome")
else:
    print("Number is not Palindrome")