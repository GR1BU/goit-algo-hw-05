def caching_fibonacci():
    cache = {0: 0, 1: 1}
    def fibonacci(n):
        if n < 0:
            raise ValueError("n має бути невід’ємним цілим числом")
        if n in cache:
            return cache[n]
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]
    return fibonacci
