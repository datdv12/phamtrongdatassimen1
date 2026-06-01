import math

# Bài 1: 
def is_even(n):
    return n % 2 == 0

def check_even_odd():
    num = int(input("Nhập số: "))
    if is_even(num):
        print("Số chẵn")
    else:
        print("Số lẻ")

# Bài 2:
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def is_perfect_square(n):
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n

def is_perfect_number(n):
    if n <= 0:
        return False
    sum_div = 1
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            sum_div += i
            if i != n // i:
                sum_div += n // i
    return sum_div == n

def check_number_properties():
    num = int(input("Nhập số: "))
    print("Là số nguyên tố:", is_prime(num))
    print("Là số chính phương:", is_perfect_square(num))
    print("Là số hoàn hảo:", is_perfect_number(num))

# Bài 3:
def find_special_numbers(arr):
    result = []
    for num in arr:
        if is_perfect_square(num) or is_prime(num):
            result.append(num)
    return result

def input_and_find_special():
    arr_input = input("Nhập mảng số, cách nhau bởi dấu cách: ")
    arr = list(map(int, arr_input.split()))
    special = find_special_numbers(arr)
    print("Các số chính phương hoặc nguyên tố:", special)

# chạy bài 
if __name__ == "__main__":
    print("Bài 1:")
    check_even_odd()
    print("\nBài 2:")
    check_number_properties()
    print("\nBài 3:")
    input_and_find_special()