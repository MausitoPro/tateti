
def get_moves (x, t) :
    memo = int_to_memo(x)
    ans = 0
    for i in memo : 
        if i == t:
            ans += 1
    return ans

def memo_to_int (x) :
    ans = 0 
    for i in range(0, 9) :
        p = 3 ** (8 - i)
        ans += x[i] * p
    return ans

def int_to_memo (x) :
    ans = []
    for i in range(0, 9):
        p = 3 ** (8 - i)
        v = x // p
        x -= (v * p)
        ans.append(v)
    return ans    

def set_memo (x, i, v) : 
    aux = int_to_memo(x)
    aux[i] = v
    return memo_to_int(aux)

def is_full (x) : 
    return get_moves(x, 0) == 0

