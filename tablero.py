from methods import * 

P1 = "x"
P2 = "o"
NOBODY = " "

def get_skin (x) :
    if (x == 0) :
        return NOBODY
    elif (x == 1) :
        return P1
    elif (x == 2) :
        return P2 

def check_input (s) : 

    if (len(s) != 2) : 
        return False
    if ((s[0] != "a") and (s[0] != "b") and (s[0] != "c")) : 
        return False
    if ((s[1] != "1") and (s[1] != "2") and (s[1] != "3")) :
        return False
    return True    

def format_input (s) :

    aux = {"a" : 0, "b" : 1, "c" : 2}
    row = aux[s[0]]
    col = int(s[1]) - 1
    return (row, col)

def show (x) :

    memo = int_to_memo(x)

    print("[", get_skin(memo[0]), "] [", get_skin(memo[1]), "] [", get_skin(memo[2]), "]")
    print("[", get_skin(memo[3]), "] [", get_skin(memo[4]), "] [", get_skin(memo[5]), "]")
    print("[", get_skin(memo[6]), "] [", get_skin(memo[7]), "] [", get_skin(memo[8]), "]")