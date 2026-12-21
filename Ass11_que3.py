print("enter number:")
No=int(input())

sum =0
while (No >0):
    sum= sum + (No % 10) 
    No = No//10
print("sum of digits is :",sum)