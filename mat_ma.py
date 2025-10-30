t = int(input())
for _ in range(t):
    numbers = input()
    check = True
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            check = False
            break
    if check == True:
        print("YES")
    else:
        print("NO")