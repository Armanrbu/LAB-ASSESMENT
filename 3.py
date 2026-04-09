import random

def moves(i):
    m = []
    if i >= 3: m.append(i-3)
    if i <= 5: m.append(i+3)
    if i % 3 != 0: m.append(i-1)
    if (i+1) % 3 != 0: m.append(i+1)
    return m

def shuffle():
    b = [1,2,3,4,5,6,7,8,0]
    i = 8
    for _ in range(50):
        j = random.choice(moves(i))
        b[i], b[j] = b[j], b[i]
        i = j
    return b, i

def show(b):
    for i in range(0,9,3):
        print(b[i:i+3])
    print()

def play():
    b, i = shuffle()
    goal = [1,2,3,4,5,6,7,8,0]

    while b != goal:
        show(b)
        x = input("move (w/a/s/d): ")

        m = moves(i)
        if x == 'w' and i >= 3: j = i-3
        elif x == 's' and i <= 5: j = i+3
        elif x == 'a' and i % 3 != 0: j = i-1
        elif x == 'd' and (i+1) % 3 != 0: j = i+1
        else: continue

        b[i], b[j] = b[j], b[i]
        i = j

    show(b)
    print("Solved")

play()