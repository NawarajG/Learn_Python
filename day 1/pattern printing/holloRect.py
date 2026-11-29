# 19. Hollow rectangle pattern
'''
* * * * * * 
*         * 
*         * 
*         * 
*         * 
* * * * * * 
'''    
rows = 6  # Number of rows
cols = 6  # Number of columns

for i in range(rows):
    if i == 0 or i == rows - 1:  # First and last rows
        print('* ' * cols)
    else:  # Middle rows
        print('* ' + '  ' * (cols - 2) + '* ')
