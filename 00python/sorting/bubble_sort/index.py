def bubble_sort(arr):
    for n in range(len(arr) -1,0,-1):
        for k in range(n):
            if arr[k] > arr[k+1]:
                temp = arr[k]
                arr[k] = arr[k+1]
                arr[k+1] = temp


arr= [5,2,7,1,3,6]
bubble_sort(arr)
print(arr)
