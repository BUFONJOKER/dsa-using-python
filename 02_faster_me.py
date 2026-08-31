def maxProfit(prices):
    min_buy = prices[0]
    max_profit = 0
    for i in range(1, len(prices)):

        day_price = prices[i]

        if min_buy > day_price:
            min_buy = day_price

        profit = day_price - min_buy

        if profit>max_profit:
            max_profit = profit


    return f" min_buy = {min_buy} , max_profit = {max_profit}"

if __name__ == "__main__":
    prices = [7, 10, 1, 3, 6, 9, 2]
    print(maxProfit(prices))