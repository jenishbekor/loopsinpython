def draw(n, ch1, ch2):
    for i in range(n):
        if i % 2 == 0:
            print(ch1, end='')
        else:
            print(ch2, end='')
    print()

def draw_rectangle(n,m,s):
    # code to draw rect with nxm size
    for i in range(n):
        '''
        for j in range(m):
            print(s, end='')
        print()
        '''
        print(s * m)

def drawf (n, m):
    for i in range(n):
        if i == 0 or  i == n - 1:
            print("*" * m)
        else:
            print("*" + " " * (m - 2) + "*" )
drawf(6,6)



