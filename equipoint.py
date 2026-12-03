n = int(input())
arr = list(map(int, input().split()))

total_sum = sum(arr)
left_sum = 0
found = False

for i in range(n):
    right_sum = total_sum - left_sum - arr[i]
    
    if left_sum == right_sum:
        print(i)
        found = True
        break
        
    left_sum += arr[i]

if not found:
    print(-1)
