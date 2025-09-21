def average(numList):
    return sum(numList)/len(numList)

print(average([10,20]))

running_sum = 0
for i in range(10):
    running_sum += 3
print(running_sum)

def mySum(num):
    running_sum = 0
    for i in range(1,num+1):
        running_sum += i
    return running_sum

print(mySum(100))
