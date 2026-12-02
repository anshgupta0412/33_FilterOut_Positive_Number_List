list1 = [75,-3,-54,75,542,-896,458,451,-872]
count_P = 0
count_N = 0

for i in list1:
    if i >= 0:
        count_P+=1
    else:
        count_N+=1

print("Positive number count is: ", count_P)
print("Positive number count is: ", count_N)