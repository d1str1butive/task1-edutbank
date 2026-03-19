start = int(input())
end = int(input())

a = 0
b = 1
found = False

while a <= end:
    if a >= start:
        print(a, end=' ')
        found = True
    
    a, b = b, a + b

if not found:
    print("В заданном диапазоне нет чисел Фибоначчи")