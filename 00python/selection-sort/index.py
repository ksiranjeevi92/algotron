def selection_sort(arr):
    for fillslot in range(len(arr)-1,0,-1):
        postitionOfMax = 0

        for location in range(1,fillslot+1):
            if arr[location] > arr[postitionOfMax]:
                postitionOfMax = location
        temp = arr[fillslot]
        arr[fillslot] = arr[postitionOfMax]
        arr[postitionOfMax] = temp
    return arr

print(selection_sort([33,1,4,36,7,12]))
