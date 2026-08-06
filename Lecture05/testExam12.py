def is_armstong(number):
    num_str = str(number)
    num_digits = len(number)
    total = 0
    for digits in num_str :
        total += int(digits) ** num_digits
    if total == number :
        return True
    else :
        return False
    
print (is_armstong (153) ) 
print(is_armstong(9474)) 
print(is_armstong(123)) 