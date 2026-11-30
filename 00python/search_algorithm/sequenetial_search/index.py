def seq_search(arr,elm):

    pos = 0
    found = False
    stopped = False

    while pos < len(arr) and not found and not stopped:
        if arr[pos] == elm:
            found =True

        else:
            if arr[pos] > elm:
                stopped = True
            else:
                pos += 1
    return found

arr = [1,2,4,3,5]

print(seq_search(arr,6))