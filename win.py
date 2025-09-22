from methods import *

def check_row (memo, i) :
    if (memo[3 * i] == memo[3 * i + 1] == memo[3 * i + 2]) : 
        return memo[3 * i]
    else : 
        return 0

def check_column (memo, i) : 
    if (memo[i] == memo[i + 3] == memo[i + 6]) :
        return memo[i]
    else : 
        return 0
    
def check_diagonal_1 (memo) :
    if (memo[0] == memo[4] == memo[8]) :
        return memo[0]
    else : 
        return 0
    
def check_diagonal_2 (memo) : 
    if (memo[2] == memo[4] == memo[6]) :
        return memo[2]
    else : 
        return 0

def has_won (x) :
    memo = int_to_memo(x)
    for i in range (0, 3) : 
        vr = check_row(memo, i)
        vc = check_column(memo, i)
        if (vr != 0) :
            return vr
        if (vc != 0) :
            return vc
    vd1 = check_diagonal_1(memo)
    vd2 = check_diagonal_2(memo)
    if (vd1 != 0) :
        return vd1
    if (vd2 != 0) :
        return vd2
    return 0
    
