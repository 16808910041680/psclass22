import random

global binary
binary = [random.randint(0, 1) for _ in range(16)]

def streak ():
    curr_streak = 0
    for i in range (len(binary) - 1):
        if binary[i] == 1:
            curr_streak += 1
        else:
            curr_streak = 0
        print (curr_streak)
    print ("Binary list: ", binary)
    reset()

def beststreak():
    curr_streak = 0
    best_streak = 0
    for i in range (len(binary) - 1):
        if binary[i] == 1:
            curr_streak += 1
        else:
            if curr_streak > best_streak:
                best_streak = curr_streak
            curr_streak = 0
    if curr_streak > best_streak:
        best_streak = curr_streak
    print ("Best streak: ", best_streak)
    print ("Binary list: ", binary)
    reset()


def twopointer():
    anotherbinary = binary.copy()
    zero = 0
    for nonzero in range (len(binary)):
        if binary[nonzero] != 0:
            binary[zero], binary[nonzero] = binary[nonzero], binary[zero]
            zero += 1
    print ("Binary list after moving zeros to the end: ", binary)
    print ("Number of zeros moved to the end: ", len(binary) - zero)
    print ("Number of ones moved to the front: ", zero)
    print ("Binary list before: ", anotherbinary)

    print ("")

    anotherbinary = binary
    reset()

def reset():
    check = input ("Enter 1, 2, of 3 to try a different function, or enter 4 to reshuffle the binary list:")
    if check == "1":
        streak()
    elif check == "2":
        beststreak()
    elif check == "3":
        twopointer()
    elif check == "4":
        binary = [random.randint(0, 1) for _ in range(16)]
        print ("Binary list reshuffled: ", binary)
        reset()
    else:
        print ("Invalid input. Please enter 1, 2, 3, or 4.")
        reset()


print ("Binary list: ", binary)
check = input ("Enter 1, 2, of 3 to choose a function, or enter 4 to reshuffle the binary list:")
if check == "1":
    streak()
elif check == "2":
    beststreak()
elif check == "3":
    twopointer()
elif check == "4":
    binary = [random.randint(0, 1) for _ in range(16)]
    print ("Binary list reshuffled: ", binary)
    reset()
else:
    print ("Invalid input. Please enter 1, 2, 3, or 4.")
    reset()