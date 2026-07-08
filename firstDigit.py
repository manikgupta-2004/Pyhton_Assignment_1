N = 5678

def first_digit(N):
    while(N >= 10):
        N = N//10
    print(N)

first_digit(N)

def last_digit(N):
    N = N%10
    print(N)

last_digit(N)