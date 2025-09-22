import time

from tablero import check_input, format_input, show
from win import has_won
from methods import * 

from challengers.defensor_1 import run as ai1_run
from challengers.defensor_1 import take_action as attack
from challengers.defensor_2 import run as ai2_run
from challengers.defensor_2 import take_action as defend

import challengers.defensor_1 as ai_1
import challengers.defensor_2 as ai_2

def player_turn (memo) : 
    s = input("Ingrese coordenadas: ")
    if check_input(s) : 
        (row, col) = format_input(s)
        aux = int_to_memo(memo)
        if (aux[3 * row + col] != 0) :
            print("Espacio ocupado, intente nuevamente")
            return player_turn(memo)
        else :
            return set_memo(memo, row * 3 + col, 2)
    else :
        print("Ha ingresado datos inválidos, intente nuevamente")
        return player_turn(memo)

def ai_turn (memo, t) : 
    if (t % 2) : 
        return attack(memo)
    else : 
        return defend(memo)

def game () :

    t = 0
    while (True) :

        done = False
        c = 0
        memo = 0

        if (t % 2) : 
            ai1_run()
            while (not done) :
                if (c % 2) :
                    memo = player_turn(memo)
                    print("Jugador: ")
                    show(memo)
                    if (has_won(memo) == 2) : 
                        print("Ganador: Jugador")
                        done = True
                else: 
                    time.sleep(1)
                    print("IA: ")
                    memo = ai_turn(memo, t)
                    show(memo)
                    if (has_won(memo) == 1) : 
                        print("Ganador: IA")
                        done = True
                    elif (is_full(memo)) : 
                        print("Empate")
                        done = True
                c += 1
        else :
            ai2_run()
            while (not done) :
                if (c % 2) :
                    time.sleep(1)
                    memo = ai_turn(memo, t)
                    print("IA: ")
                    show(memo)
                    if (has_won(memo) == 1) : 
                        print("Ganador: IA")
                        done = True
                else: 
                    memo = player_turn(memo)
                    print("Jugador: ")
                    show(memo)
                    if (has_won(memo) == 2) : 
                        print("Ganador: Jugador")
                        done = True
                    elif (is_full(memo)) : 
                        print("Empate")
                        done = True
                c += 1
        t += 1