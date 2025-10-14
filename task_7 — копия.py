def digit_root(num):
    while num >= 10:  # пока число не однозначное
        # разбиваем число на цифры и суммируем их
        num = sum(int(digit) for digit in str(num))
    return num

# Примеры:
print(digit_root(4851))    
print(digit_root(97569))   
print(digit_root(889987))  
print(digit_root(10000000))
print(digit_root(10000000000))
print(digit_root(-10000000000))