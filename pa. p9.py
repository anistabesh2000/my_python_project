numbers=[5,12,7,19,3,25,8]
thereshold=20
total=0
count=0
for n in numbers:
    if n>thereshold:
        total+=n 
        count+=1
if count>0:
    average=total/count
    print("Average of numbers>",thereshold,"is",average)
else:
    print("No numbers greater than",thereshold)    
