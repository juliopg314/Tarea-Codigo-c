import random
import math

flag = 0

def geometric_mean(data):
    product = 1
    for x in data:
        product *= x
    return product**(1/len(data))

def arithmetic_mean(data):
    return sum(data) / len(data)

n = int(input("Enter the number of random numbers to generate: "))

for i in range(1000000):
    random_numbers = [random.uniform(0, 1000) for _ in range(n)]
    
    am = arithmetic_mean(random_numbers)
    gm = geometric_mean(random_numbers)
    
    # Condición corregida para mostrar cuando son aproximadamente iguales
    if abs(am - gm) < 0.0001:  # Cuando la diferencia es muy pequeña
        print(f"Set {i+1}:")
        print(f"Numbers: {random_numbers}")
        print(f"Arithmetic Mean: {am}")
        print(f"Geometric Mean: {gm}")
        print(f"Difference: {abs(am - gm)}")
        print("-" * 50)
        flag = 1

if flag == 0:
    print("No sets found where AM ≈ MG within tolerance.")
            
