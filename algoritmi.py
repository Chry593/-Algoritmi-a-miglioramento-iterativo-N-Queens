import NQueens as q
import random
import math
def steepest_descent_restart(stato: q.Nqueens): #passo il problema
    restart = 0 

    while restart < 50:
        print(f"restart: {restart}")
        
        # stato attuale
        stato_corrente = stato.random_state()
        costo_stato_corrente = stato.costo(stato_corrente)
        vicini = stato.genera_vicini(stato_corrente)
        lista_costi = [0] * len(vicini)

        # print
        print(f"stato inziale {stato_corrente}, con costo {costo_stato_corrente}")
        stato.print_schacchiera(stato_corrente)
        print("\n")
        
        while costo_stato_corrente != 0:

            # calcolo il costo di tutti i vicini e inserisco nella lista
            for i in range(len(vicini)):
               lista_costi[i] = stato.costo(vicini[i]) # recupero tramite indice anche lo stato del vicino
            
            costo_minimo = min(lista_costi)
            if costo_minimo < costo_stato_corrente: # abbiamo trovato uno stato con costo migliore 
                stato_corrente = vicini[lista_costi.index(costo_minimo)] # applichiamo lo stesso procedimento allo stato corrente
                costo_stato_corrente = stato.costo(stato_corrente)
                vicini = stato.genera_vicini(stato_corrente)
            else: # non abbiamo miglioramento, facciamo il restart
                restart += 1
                break
        
        if costo_stato_corrente == 0:
            return stato_corrente


        
    return "fallimento"

def steepest_ascent_restart(stato: q.Nqueens): #cercare il valore piu' alto, quindi metto -costo
    restart = 0 

    while restart < 50:
        print(f"restart: {restart}")
        
        # stato attuale
        stato_corrente = stato.random_state()
        fitness_stato_corrente = - stato.costo(stato_corrente)
        vicini = stato.genera_vicini(stato_corrente)
        lista_fitness = [0] * len(vicini)

        # print
        print(f"stato inziale {stato_corrente}, con costo {fitness_stato_corrente}")
        stato.print_schacchiera(stato_corrente)
        print("\n")
        
        while fitness_stato_corrente != 0:

            # calcolo il costo di tutti i vicini e inserisco nella lista
            for i in range(len(vicini)):
               lista_fitness[i] = -stato.costo(vicini[i]) # recupero tramite indice anche lo stato del vicino
            
            fitness_max = max(lista_fitness)
            if fitness_max > fitness_stato_corrente: # abbiamo trovato uno stato con costo migliore 
                stato_corrente = vicini[lista_fitness.index(fitness_max)] # applichiamo lo stesso procedimento allo stato corrente
                fitness_stato_corrente = -stato.costo(stato_corrente)
                vicini = stato.genera_vicini(stato_corrente)
            else: # non abbiamo miglioramento, facciamo il restart
                restart += 1
                break
        
        if fitness_stato_corrente == 0:
            return stato_corrente


        
    return "fallimento"


def firstchoice_hill_climbing_restarts(stato: q.Nqueens): # prendo il primo stato con costo migliore che trovo
    restart = 0 

    while restart < 50:
        print(f"restart: {restart}")
        
        # stato attuale
        stato_corrente = stato.random_state()
        costo_stato_corrente = stato.costo(stato_corrente)
        vicini = stato.genera_vicini(stato_corrente)

        # print
        print(f"stato inziale {stato_corrente}, con costo {costo_stato_corrente}")
        stato.print_schacchiera(stato_corrente)
        print("\n")
        
        while costo_stato_corrente != 0:

            mossa_trovata = False
            # calcolo il costo di tutti i vicini e prendo il primo migliore che trovo
            for i in range(len(vicini)):
                costo_vicino = stato.costo(vicini[i])
                if costo_vicino < costo_stato_corrente: # abbiamo trovato uno stato con costo migliore 
                    stato_corrente = vicini[i]
                    costo_stato_corrente = costo_vicino
                    vicini = stato.genera_vicini(stato_corrente)
                    mossa_trovata = True
                    break #interrompo il for
            
            # controllo se ha trovato lo stato obiettivo
            if costo_stato_corrente == 0:
                return stato_corrente
            
            if not mossa_trovata:
                # non abbiamo miglioramento, facciamo il restart
                restart += 1
                break
            

    return "fallimento"
  

def simulated_annealing(stato: q.Nqueens, velocita_raffr: int):
    t = velocita_raffr
    stato_corrente = stato.random_state()
    costo_stato_corrente = stato.costo(stato_corrente)
    vicini = stato.genera_vicini(stato_corrente)

    print(f"Stato iniziale: {stato_corrente} con costo: {costo_stato_corrente}" )

    while t > 0.01:
        vicino_casuale = random.choice(vicini) # prendo un vicino casuale
        costo_vicino = stato.costo(vicino_casuale) # ne calcolo il costo

        print(f"\nStato vicino: {vicino_casuale} con costo: {costo_vicino}" )

        if costo_vicino < costo_stato_corrente: # se minore allora prendo il vicino come nuovo stato 
            print(f"Scelta del migliore, temperatura {t}")
            stato_corrente = vicino_casuale
            costo_stato_corrente = costo_vicino
            vicini = stato.genera_vicini(stato_corrente)
        else: 
            delta = abs(costo_stato_corrente - costo_vicino)
            probabilita = math.exp(-delta/t) # e^-delta/t

            # scegliamo se prenderlo  o meno
            scelta = random.uniform(0,1) # numero casuale fra 0 e 1
            if scelta < probabilita: # viene preso
                stato_corrente = vicino_casuale
                costo_stato_corrente = costo_vicino
                vicini = stato.genera_vicini(stato_corrente)

                print(f"Scelta del peggiore, temperatura {t}")
            else:
                print(f"Peggiore non scelto, temperatura {t}")
        if costo_stato_corrente == 0:
            return stato_corrente
        # diminuisco la temperatura in modo moltiplicativo
        t *= 0.95
    return "fallimento"
               
     



            


