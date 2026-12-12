def rainwater(n):
    bars = [0,n,0,n,0]
    return min(max(bars[:3]),max(bars[2:]))-bars[2]
input("prss enter")
print(" rainwater(3) =",rainwater(3))
n = int(input("Enter bar height(try 5 or 6): "))
guess = input("What is rainwater(" + str(n) + ")?")
input("press enter")
print("   rainwater(" + str(n) + ")=",rainwater(n),"your guesss:",guess)