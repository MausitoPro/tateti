import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import random
from win import has_won
from methods import *
from tablero import * 

MAXN = 100000

memo = np.full(MAXN, -1)

def suitable (x) : 

    xl = int_to_memo(x)

    for i in range(0, 9) : 
        if (xl[i] == 0) :
            aux = set_memo(x, i, 2)
            anss = solve(aux)
            if (anss == -1) : return False

    return True

def solve (x) : 

    if (has_won(x) == 2) : 
        memo[x] = -1 
        return memo[x]

    if (is_full(x)) : 
        memo[x] = x
        return memo[x]

    xl = int_to_memo(x)

    options = []

    for i in range(0, 9) :
        if (xl[i] == 0) :
            aux = set_memo(x, i, 1)
            if has_won(aux) :
                memo[x] = aux
                return memo[x] 
            ans = suitable(aux)
            if ans : 
                options.append(aux)
            
    if (len(options) > 0) :
        memo[x] = options[random.randint(0, len(options) - 1)]
    else : 
        memo[x] = -1

    return memo[x]

def run () :

    for i in range (MAXN) : 
        memo[i] = -1

    aux = [0, 0, 0, 0, 0, 0, 0, 0, 0]

    for i in range (0, 9) : 
        aux[i] = 2
        x = memo_to_int(aux)
        solve(x)
        aux[i] = 0

def take_action (x) : 
    
    return memo[x]

