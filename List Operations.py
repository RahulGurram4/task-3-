# Section 7: List Operations (36–40)
                            
numbers = [10,20,30,40,50]
numbers.append(60)
numbers.append(70)
numbers.append(80)

print(numbers)

numbers = [10,20,30,40,50]
numbers.insert(2,25)
print(numbers)

lst = ['a','b','c','d']
lst.remove('a')
print(lst)

lst = ['a','b','c','d']
rev = []
for i in range(len(lst)-1,-1,-1):
    rev.append(lst[i])
print(rev)

lst = [1,4,3,9,2,7,5,6,8]


#bubble sort implementation

for i in range(len(lst)):
    for j in range(len(lst) - i - 1):
        if lst[j] > lst[j+1]:
            lst[j],lst[j+1] = lst[j+1],lst[j]
            
print(lst)