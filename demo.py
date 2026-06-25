# print("he " * 10)
# print ("path: C: \\new_folder\\notes\\\"day1\" .txt")
# print ("hello " + "sorld")
arr = [1, -14, 2, 10, 33, 21, -15, 0];
# sum = 0;
# max = max

# for i in range(len(arr)) :
#     sum +=arr[i];
# if(sum < 0) : sum = 0
# if(sum > max) : max = sum

def maxSubarray(arr): 
    # n = len(arr)
    sum = 0
    max_sum = float('-inf')
    
    for nums in arr: 
        sum += nums
        
        if(sum < 0) : sum = 0
        
        if (sum > max_sum) : max_sum = sum
        
    return max_sum    


print(maxSubarray(arr))


# best time to buy and sell stocks 
prices_to_buy_and_sell = [7, 1, 2, 3, 5, 6, 4]

def best_Time(prices):
    max_profit = 0
    min_price = float('inf')
    if (len(prices) < 2 or prices == None) : return max_profit
    
    for price in prices : 
        min_price = min(price, min_price)
        max_profit = max(price - min_price, max_profit)
        
    return max_profit    


print(best_Time(prices_to_buy_and_sell))