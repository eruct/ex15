rows, cols = 5, 20

for i in range(rows):
    for j in range(cols):
        if (i + j) % 4 == 0:
            print('|', end='')
        elif (i + j) % 4 == 2:
            print('-', end='')
        else:
            print(' ', end='')
    print()