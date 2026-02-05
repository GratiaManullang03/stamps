def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def main():
    results = []
    for i in range(100, 0, -1):
        if is_prime(i):
            continue
        
        if i % 3 == 0 and i % 5 == 0:
            results.append("FooBar")
        elif i % 3 == 0:
            results.append("Foo")
        elif i % 5 == 0:
            results.append("Bar")
        else:
            results.append(str(i))
    
    print(", ".join(results))

if __name__ == "__main__":
    main()
