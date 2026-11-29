def is_perfect_square_binary(n: int) -> bool:
    if n < 0:
        return False
    if n in (0, 1):
        return True
        
    low = 1
    high = n // 2  # The square root of any number >= 2 is always less than or equal to n // 2
    
    while low <= high:
        mid = (low + high) // 2
        square = mid * mid
        
        if square == n:
            return True
        elif square < n:
            low = mid + 1
        else:
            high = mid - 1
            
    return False

# ---- Test Cases ----
print(is_perfect_square_binary(144)) # True (12 * 12)
print(is_perfect_square_binary(1000)) # False
