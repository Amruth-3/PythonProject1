# def sum(n):
#     if(n==0):
#         return 0
#     return sum(n-1) + n
# cal_sum=sum(5)
# print(cal_sum)      #practice 1
#
#


def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return fact(n-1)*n
print(fact(1))