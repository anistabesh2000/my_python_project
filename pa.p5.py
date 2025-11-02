grades=[90,70,85,60]
def check_pass(score):
    if score>=75:
        print(score,"pass")
    else:
        print(score,"Fail")
for g in grades:
    check_pass(g)            