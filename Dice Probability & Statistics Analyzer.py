import random
Rolls = []
for i in range(100):
    dice = random.randint(1,6)
    Rolls.append(dice)

    mean =sum(Rolls) / len(Rolls)
    print("mean:",mean)
    count_6 =Rolls.count(6)
    probability = count_6/ len (Rolls)
    print("probability of 6:",probability)

    print("dice rolls:",Rolls)
    print("mean:",mean)
    print("probability of sixex:",count_6)
    print("probability of 6:",probability)
