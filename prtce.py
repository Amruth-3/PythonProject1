#multiplication table
# n=int(input("enter a number:")
#
# for i in range(1,11):
#     print(n*i)


n = int(input("Enter a number:"))
sum=1
for i in range(1, n + 1):
    sum*=i               #use + for sum,*for factorial
print(sum)