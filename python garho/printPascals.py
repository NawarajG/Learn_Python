# Print Pascal’s Triangle up to \[N\] rows.
def generate_pascals_triangle(n: int) -> list[list[int]]:
    """Generates Pascal's Triangle up to N rows using dynamic list arrays."""
    if n <= 0:
        return []
        
    triangle = [[1]]  # Row 1 base configuration
    
    for row_idx in range(1, n):
        prev_row = triangle[row_idx - 1]
        # Every row starts with a 1
        current_row = [1]
        
        # Calculate intermediate values between the outer 1s
        for j in range(1, row_idx):
            # Sum the two items directly above from the previous row
            middle_value = prev_row[j - 1] + prev_row[j]
            current_row.append(middle_value)
            
        # Every row ends with a 1
        current_row.append(1)
        triangle.append(current_row)
        
    return triangle

def print_pascals_triangle(n: int):
    """Formats and prints Pascal's triangle as a beautifully centered grid."""
    triangle = generate_pascals_triangle(n)
    
    # Calculate the max width based on the bottom row string length to ensure padding fits
    max_width = len(" ".join(map(str, triangle[-1]))) if triangle else 0
    
    print(f"=== Pascal's Triangle (Rows: {n}) ===")
    for row in triangle:
        row_str = " ".join(map(str, row))
        # Center the row string within the maximum bottom width space
        print(row_str.center(max_width))

# Test execution for 5 rows
print_pascals_triangle(5)
