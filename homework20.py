tup1 = (4,3,2,2,-1,18)
tup2 = (2,4,8,8,3,2,9)
new  = 1
name = [tup1,tup2]
for x in range(2):
    new = 1
    for i in name[x]:
        new*= i
    print(F"tuple{x} is {new}")