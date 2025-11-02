grades={}
while True:
    name=input("Enter name:")
    if name=="done":
        break
    score=input("Enter score:")
    grades[name]=score
print("All grades:",grades)    


