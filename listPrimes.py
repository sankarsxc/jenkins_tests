n = 100

def check_prime(x):
    prime = True
    
    for i in range(2,x):
        if x%i ==0:
            prime = False
            break
    
    return prime


for i in range(3,n):
    if check_prime(i):
        print(i)

