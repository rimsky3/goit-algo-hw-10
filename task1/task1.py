import timeit

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
    return result

def find_min_coins(amount):
    coins = [50, 25, 10, 5, 2, 1]
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result

if __name__ == '__main__':
    amount = 113
    print(f"Сума: {amount}")
    print(f"Жадібний алгоритм: {find_coins_greedy(amount)}")
    print(f"Динамічне програмування: {find_min_coins(amount)}")

    # Time profiling
    print("\nПорівняння часу виконання:")
    
    greedy_time = timeit.timeit("find_coins_greedy(113)", globals=globals(), number=1000)
    dp_time = timeit.timeit("find_min_coins(113)", globals=globals(), number=1000)
    print(f"  Сума 113 | Жадібний: {greedy_time:.5f} сек | ДП: {dp_time:.5f} сек")
    
    greedy_time_large = timeit.timeit("find_coins_greedy(10000)", globals=globals(), number=100)
    dp_time_large = timeit.timeit("find_min_coins(10000)", globals=globals(), number=100)
    print(f"Сума 10000 | Жадібний: {greedy_time_large:.5f} сек | ДП: {dp_time_large:.5f} сек")
