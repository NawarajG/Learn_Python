# 5.Right-aligned right-angled triangle of stars
'''
          *
        * *
      * * *
    * * * *
  * * * * *
* * * * * *

'''
rows = 6  # Number of rows in the triangle

for i in range(1, rows + 1):
    print(' ' * (rows - i) + '* ' * i)