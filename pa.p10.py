def average_above_threshold(numbers,threshold):
    total=0
    count=0
    for n in numbers:
        if n> threshold:
            total+=n
            count+=1
    if count==0:
        return None
    return total/ count
numbers=[5,12,7,19,3,25,8]
print(average_above_threshold(numbers,10))
print(average_above_threshold(numbers,20))
