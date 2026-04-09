import algoritmi as a
import NQueens as q




dimensione = 4
stato = q.Nqueens(dimensione)



print("Algoritmi a miglioramento iterativo - NQueens")
scelta = input("Scegli algoritmo: \n1) Steepest Descent Restart\n2) Steepest Ascent Restart\n3) First-choice Hill Climbing Restart\n4) Simulated Annealing\n")


match int(scelta):
    case 1:
        #steepest_descent_restart
        print("---Steepest Descent Restart---")
        r = a.steepest_descent_restart(stato)
        if r !="fallimento":
            c = stato.costo(r)
            print(f"Stato obiettivo: {r}, con costo: {c}")
            stato.print_schacchiera(r)
        else:
            print(r)
    case 2:
        #steepest_descent_restart
        print("---Steepest Ascent Restart---")
        r = a.steepest_ascent_restart(stato)
        if r !="fallimento":
            c = stato.costo(r)
            print(f"Stato obiettivo: {r}, con costo: {c}")
            stato.print_schacchiera(r)
        else:
            print(r)
    case 3:
        #firsthoice_hill_climbing_restarts
        print("---First-choice Hill Climbing Restart---")
        r = a.firstchoice_hill_climbing_restarts(stato)
        if r !="fallimento":
            c = stato.costo(r)
            print(f"Stato obiettivo: {r}, con costo: {c}")
            stato.print_schacchiera(r)
        else:
            print(r)
    case 4:
        #simulated_annealing
        print("---Simulated Annealing---")
        r = a.simulated_annealing(stato,100)
        if r !="fallimento":
            c = stato.costo(r)
            print(f"Stato obiettivo: {r}, con costo: {c}")
            stato.print_schacchiera(r)
        else:
            print(r)
