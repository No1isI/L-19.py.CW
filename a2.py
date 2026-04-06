Lst = [10,23,42,8,4,45]
print('List :',Lst)

sum = 0

for i in Lst:
    sum =sum + i

print('Sum = ',sum)

avg = sum /len(Lst)

print('average = ',avg)


Lst.sort()
print('Smallet No.:', Lst[0])
print('Largest No.:', Lst[-1])