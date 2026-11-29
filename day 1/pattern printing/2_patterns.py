# 6. Right-aligned inverted right-angled triangle of stars
'''
* * * * * *
* * * * *
* * * *
* * *
* * 
* 

'''    
rows = 6  # Number of rows in the triangle

for i in range(rows, 0, -1):
    print(' ' * (rows - i) + '* ' * i)

# 7. Right-aligned rectangle of stars
'''
     * * * * * * 
    * * * * * * 
   * * * * * * 
  * * * * * * 
 * * * * * * 
* * * * * * 

'''    
rows = 6  # Number of rows in the rectangle
columns = 6  # Number of columns in the rectangle

for _ in range(rows):
    print(' ' * (rows - columns) + '* ' * columns)

# 8. Right-aligned pyramid of stars
'''
           * 
         * * * 
       * * * * * 
     * * * * * * * 
   * * * * * * * * * 
 * * * * * * * * * * *     

'''    
rows = 6  # Number of rows in the pyramid

for i in range(1, rows + 1):
    print(' ' * (rows - i) + '* ' * (2 * i - 1))

# 9. Inverted pyramid of stars
'''
 * * * * * * * * * * * 
   * * * * * * * * * 
     * * * * * * * 
       * * * * * 
         * * * 
           * 
'''    

rows = 6  # Number of rows in the pyramid

for i in range(rows, 0, -1):
    print(' ' * (rows - i) + '* ' * (2 * i - 1))

# 10. Diamond-shaped pattern of stars
'''
           * 
         * * * 
       * * * * * 
     * * * * * * * 
   * * * * * * * * * 
 * * * * * * * * * * * 
   * * * * * * * * * 
     * * * * * * * 
       * * * * * 
         * * * 
           * 
'''    

rows = 6  # Number of rows for the top half of the diamond

# Top half (pyramid)
for i in range(1, rows + 1):
    print(' ' * (rows - i) + '* ' * (2 * i - 1))

# Bottom half (inverted pyramid)
for i in range(rows - 1, 0, -1):
    print(' ' * (rows - i) + '* ' * (2 * i - 1))

# 11.Diamond-like pattern with stars
'''
* 
* * 
* * * 
* * * * 
* * * * * 
* * * * * *   
* * * * * 
* * * * 
* * * 
* * 
* 
'''    

rows = 6  # Number of rows for the top half of the pattern

# Top half (increasing stars)
for i in range(1, rows + 1):
    print('* ' * i)

# Bottom half (decreasing stars)
for i in range(rows - 1, 0, -1):
    print('* ' * i)


# 12. Center-aligned diamond-like pattern with stars
'''
          * 
        * * 
      * * * 
    * * * * 
  * * * * * 
* * * * * * 
  * * * * * 
    * * * * 
      * * * 
        * * 
          * 

'''    
rows = 6  # Number of rows for the top half of the pattern

# Top half (increasing stars)
for i in range(1, rows + 1):
    print(' ' * (rows - i) + '* ' * i)

# Bottom half (decreasing stars)
for i in range(rows - 1, 0, -1):
    print(' ' * (rows - i) + '* ' * i)


# 13. Plus-shaped pattern of stars 
'''
   *   
   *   
   *   
*******
   *   
   *   
   *  
'''    
rows = 7  # Total number of rows (must be an odd number)
mid = rows // 2  # Middle row index

for i in range(rows):
    if i == mid:
        print('* ' * rows)  # Print the horizontal line
    else:
        print(' ' * mid + '*')  # Print the vertical line

# 14. X-shaped pattern of stars
'''
*     *
 *   * 
  * *  
   *   
  * *  
 *   * 
*     *
'''    
rows = 7  # Total number of rows (should be odd for symmetry)

for i in range(rows):
    for j in range(rows):
        if j == i or j == rows - i - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()


# 15. Double X-shaped pattern of stars
'''
*                 * 
* *             * * 
* * *         * * * 
* * * *     * * * * 
* * * * * * * * * * 
* * * * * * * * * * 
* * * *     * * * * 
* * *         * * * 
* *             * * 
*                 * 

'''   
rows = 10  # Total number of rows (should be even for symmetry)

half = rows // 2  # Half the rows for upper and lower parts

for i in range(rows):
    for j in range(rows):
        if i < half:  # Upper half
            if j <= i or j >= rows - i - 1:
                print('*', end=' ')
            else:
                print(' ', end=' ')
        else:  # Lower half
            if j <= rows - i - 1 or j >= i:
                print('*', end=' ')
            else:
                print(' ', end=' ')
    print()


# 16. Diamond-like pattern with hollow spaces

'''
* * * * * * * * * * 
* * * *     * * * * 
* * *         * * * 
* *             * * 
*                 * 
*                 * 
* *             * * 
* * *         * * * 
* * * *     * * * * 
* * * * * * * * * * 

'''
rows = 10  # Total number of rows (should be even for symmetry)

half = rows // 2  # Half the rows for upper and lower parts

for i in range(rows):
    for j in range(rows):
        if i < half:  # Upper half
            if j < half - i or j >= half + i:
                print('*', end=' ')
            else:
                print(' ', end=' ')
        else:  # Lower half
            if j < i - half + 1 or j >= rows - (i - half + 1):
                print('*', end=' ')
            else:
                print(' ', end=' ')
    print()


# 17. Hollow diamond pattern
'''
 * * * * * * * * * 
   * * * * * * * 
     * * * * * 
       * * * 
         * 
       * * * 
     * * * * * 
   * * * * * * * 
 * * * * * * * * * 
'''   

rows = 5  # Number of rows for the upper half (including the middle line)

# Upper half (inverted pyramid)
for i in range(rows, 0, -1):
    print(' ' * (rows - i) + '* ' * i)

# Lower half (upright pyramid)
for i in range(2, rows + 1):
    print(' ' * (rows - i) + '* ' * i)


# 18. Sandglass pattern with a gap in the middle for upper rows 
'''
 ***   ***
***** *****
***********
 *********
  *******
   *****
    ***
     *
'''    
rows = 4  # Number of rows for the upper section (excluding the bottom row)

# Upper half (includes gap in the middle)
for i in range(1, rows + 1):
    stars = '*' * (2 * i - 1)
    gap = ' ' * (2 * (rows - i))
    print(stars + gap + stars)

# Lower half (inverted pyramid)
for i in range(rows, 0, -1):
    print(' ' * (rows - i) + '*' * (2 * i - 1))




# 20. Hollow diamond pattern
'''
    *
   * *
  *   *
 *     *
*       *
 *     *
  *   *
   * *
    *
'''        

rows = 5  # Height of the diamond (upper half + middle row)

# Upper half (including the middle row)
for i in range(1, rows + 1):
    print(' ' * (rows - i), end='')  # Leading spaces
    if i == 1:  # First row, a single star
        print('*')
    else:  # Middle rows with two stars and spaces in between
        print('*' + ' ' * (2 * i - 3) + '*')

# Lower half (excluding the middle row)
for i in range(rows - 1, 0, -1):
    print(' ' * (rows - i), end='')  # Leading spaces
    if i == 1:  # Last row, a single star
        print('*')
    else:  # Middle rows with two stars and spaces in between
        print('*' + ' ' * (2 * i - 3) + '*')


# 21. Hollow cross pattern
'''
 * * * * * * * * * 
   *           * 
     *       * 
       *   * 
         * 
       *   * 
     *       * 
   *           * 
 * * * * * * * * * 

'''       
rows = 5  # Height of the cross (upper half including middle row)

# Upper half including middle row
for i in range(1, rows + 1):
    print(' ' * (i - 1), end='')  # Leading spaces
    print('*', end='')
    if i != 1 and i != rows:  # Only print the space between stars for middle rows
        print(' ' * (2 * (rows - i) - 1), end='')  # Space between stars
    if i != 1:  # Avoid printing an additional star at the end of the first row
        print('*')
    else:
        print()  # For the first row, just print the star and move to the next line

# Lower half (inverted cross)
for i in range(rows - 1, 0, -1):
    print(' ' * (i - 1), end='')  # Leading spaces
    print('*', end='')
    if i != 1:  # Only print the space between stars for middle rows
        print(' ' * (2 * (rows - i) - 1), end='')  # Space between stars
    print('*')

# 22. v shaped 
'''
*       *
 *     * 
  *   *  
   * *   
    *    

'''    

def v_star_pattern(n):
    for i in range(n):
        for j in range(2 * n - 1):
            if j == i or j == (2 * n - 2 - i):  # Fixed the right arm condition
                print("*", end="")
            else:
                print(" ", end="")  # Print space instead of an empty string
        print()

# Example usage:
v_star_pattern(5)


