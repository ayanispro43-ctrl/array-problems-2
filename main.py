def max_profit(n):
    prices = list(range(n,0,-1)) + list(range(1,n+1))
    min_price,profit = prices[0],0
    for p in prices[1:]:
        min_price = min(min_price,p)
        profit = max(profit,p-min_price)
    return profit
input("press enter")
print("max_profit(4) =",max_profit(4))
n = int(input("Enter n(try 6 or 7)"))
guess = input("What is max_profit(" + str(n) + ")?")
input("press enter")
print("   max_profit(" + str(n) + ")=", max_profit(n),"yourn guess:",guess)