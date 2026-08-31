# Given an array prices[] of non-negative integers, representing the prices of the stocks on different days, return the maximum profit possible by buying and selling the stocks on different days when at most one transaction is allowed. Here one transaction means 1 buy + 1 Sell. If it is not possible to make a profit then return 0.

# Note: Stock must be bought before being sold.

# Examples:

# Input: prices[] = [7, 10, 1, 3, 6, 9, 2]
# Output: 8
# Explanation: Buy for price 1 and sell for price 9.

# Input: prices[] = [7, 6, 4, 3, 1]
# Output: 0
# Explanation: Since the array is sorted in decreasing order, 0 profit can be made without making any transaction.

# Input: prices[] = [1, 3, 6, 9, 11]
# Output: 10
# Explanation: Since the array is sorted in increasing order, we can make maximum profit by buying at price[0] and selling at price[n-1]

def main(prices):

    n = len(prices)

    profit = 0
    buy = 0
    sell = 0
    profit_dict = {}

    for i in range(0,n):

        buy = prices[i]

        for j in range(i+1,n):

            sell = prices[j]

            if sell - buy > profit:
                profit = sell - buy
                profit_dict = {
                    'profit':profit,
                    'buy':buy,
                    'sell':sell
                }


    if profit >= 0:
        return profit_dict
    else:
        return f"No profit"

if __name__=="__main__":

    prices = [7, 6, 4, 3, 1]

    print(main(prices=prices))

    prices = [7, 10, 1, 3, 6, 9, 2]

    print(main(prices))

    prices= [7, 6, 4, 3, 1]
    # Output: 0
    print(main(prices))
    # Explanation: Since the array is sorted in decreasing order, 0 profit can be made without making any transaction.

    prices = [1, 3, 6, 9, 11]
    # Output: 10
    print(main(prices))
    # Explanation: Since the array is sorted in increasing order, we can make maximum profit by buying at price[0] and selling at price[n-1]