#multiplication table
# n=int(input("enter a num:"))
# i=1
# while i<=10:
#     print(n*i)
#     i+=1


#print some elements
# num=[1,4,9,16,35,36,49,64,81,100]
#
# idx=0
# while idx<len(num):
#     print(num[idx])
#     idx+=1


#searching for an element
num=(1,4,9,16,35,36,49,64,81,100,36)
idx=0
while idx<len(num):
    if num[idx]==36:
        print("found 36 at ",idx)
        break
    else:
        print("not found")
    idx+=1
print("end of loop")