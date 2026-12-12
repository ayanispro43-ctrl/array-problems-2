def total_profit(n):
    prices = [1,n,1,n,1]
    profit = 0
    for i in range(1,len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i] - prices[i-1]
    return profit
input("press enter")
print("total_profit(4)=",total_profit(4))
n = int(input("Enter n try 6 or 7   "))
guess = input("What is total profit(" + str(n) +")?")
input("press enter")
print("total_profit(" + str(n) + ")=",total_profit(n),"your guess:",guess)