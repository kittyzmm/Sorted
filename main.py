import time
import random

def bubble_sort(arr):
    n = len(arr)
    permutation = 0 #перестановка
    comparison = 0 #сравнение
    for i in range(n):
        for j in range(0, n-i-1):
            comparison += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                permutation += 1
    return arr, comparison, permutation

def selection_sort(arr):
    n = len(arr)
    permutation = 0 #перестановка
    comparison = 0 #сравнение
    for i in range(n):  
        min_index = i  
        for j in range(i + 1, n): 
            comparison += 1 
            if arr[j] < arr[min_index]:  
                min_index = j  
                arr[i], arr[min_index] = arr[min_index], arr[i]  
            permutation += 1
    return arr, comparison, permutation

def insertion_sort(arr):
    n = len(arr)
    permutation = 0 #перестановка
    comparison = 0 #сравнение
    for i in range(1, n):  
        key = arr[i]  
        permutation += 1
        j = i - 1  
        while j >= 0 and key < arr[j]:
            comparison += 1
            arr[j + 1] = arr[j]
            permutation += 1
            j -= 1
        if j >= 0:
            comparison += 1
        arr[j + 1] = key
    return arr, comparison, permutation

def main():
    size = 1000 
    tests = {
        "По возрастанию": list(range(size)),
        "По убыванию": list(range(size-1, -1, -1)),
        "Случайный": random.sample(range(size), size)
    }
    for description, array in tests.items():
        start_time = time.time()
        sorted_arr, comparison, permutation = bubble_sort(array.copy())
        end_time = time.time()
        print(f"{description:<15} {'Bubble':<15}  {comparison:<12} {permutation:<12} {end_time - start_time:.6f} сек")

        start_time = time.time()
        sorted_arr, comparison, permutation = selection_sort(array.copy())
        end_time = time.time()
        print(f"{description:<15} {'Selection':<16} {comparison:<12} {permutation:<12} {end_time - start_time:.6f} сек")

        start_time = time.time()
        sorted_arr, comparison, permutation = insertion_sort(array.copy())
        end_time = time.time()
        print(f"{description:<15} {'Insertion':<16} {comparison:<12} {permutation:<12} {end_time - start_time:.6f} сек")

if __name__ == "__main__":
    main()