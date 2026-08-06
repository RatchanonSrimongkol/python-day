def is_ime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        return False
    return True

def generate_primes(n):
    primes = [str(num) for unm in range(2, n + 1) if is_prime(num)]
    return " , ".join(primes)

print(generate_primes(10))
print(generate_primes(20))
print(generate_primes(1))
print(generate_primes(2))