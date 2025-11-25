import random,time
start = time.time()
y=100000
items = [random.randint(0,10000) for x in range(y)]
def selectionSort(items, size):
    for ind in range(size):
        min_index = ind

        for j in range(ind + 1, size):
            if items[j] < items[min_index]:
                min_index = j

        items[ind], items[min_index] = items[min_index], items[ind]

arr = [-2, 45, 0, 11, -9, 88, -97, -202, 747]
size = len(items)
selectionSort(items, size)

end=time.time()
speed= round(end-start,5)
print(f'Time taken: {speed}')
