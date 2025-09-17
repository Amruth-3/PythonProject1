tup=[1,4,9,16,25,36,49,64]
x=int(input("enter a num from tup:"))
idx=0
for i in tup:
    if(i==x):
        print("num found at ",idx)
    idx+=1
