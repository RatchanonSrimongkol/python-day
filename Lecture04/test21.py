columns = int(input('how manr columns '))

for i in range(1, 101):
    print(f"(1:3)" , end=" ")
    if i % columns == 0:
        print()