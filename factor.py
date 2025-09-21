def factors(num):
    factor_list = []
    for i in range(1,num+1):
        if num % i == 0:
            factor_list.append(i)
    return factor_list

def gcf(num1,num2):
    num1_factor = factors(num1)
    num2_factor = factors(num2)
    return max(set(num1_factor) & set(num2_factor))
    

print(factors(120))
print(gcf(150,138))