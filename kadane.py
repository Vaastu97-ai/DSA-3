def kadane(arr):
    if not arr:
        return None
    
    current_sum = max_sum = arr[0]

    start = end = temp_start = 0

    for i in range (1 , len(arr)):

        if arr[i] > current_sum +arr[i]:
    
            current_sum = arr[i]
            temp_start = i
        else:
            current_sum += arr[i]
        
        if current_sum > max_sum:
            current_sum = max_sum
            start = temp_start
            end = i

    return max_sum, arr[start : end+1]

arr = list(map(int , input("Enter the array elements :").split()))

print("The maximum sum is :",kadane(arr))