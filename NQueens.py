import random

class Nqueens:
    def __init__(self, dimensione: int):
        self.d = dimensione
    
    # non uso una matrice ma una lista, dove l'indice rappresenta la colonna e il valore relativo all'indice rappresenta dove e' posizionata la regina 
    def random_state(self):
        schacchiera = [0] * self.d
        
        for i in range(len(schacchiera)):
            schacchiera[i] = random.randint(0,self.d - 1) # inserisce la regina nella riga 0 a n-1 nella colonna i
        
        return schacchiera # ritorno lo stato della scacchiera

    # controllo se le regina sono nella stessa riga o stessa diagonale
    def costo(self,stato: list):
        costo = 0
        for i in range(len(stato)):
            for j in range(i+1,len(stato)):
                #print(f"Sono negli stati: {stato[i]} e {stato[j]}")
                if stato[i] == stato[j]: 
                    #print(f"stessa riga {stato[i]} e {stato[j]}")
                    costo += 1
                if abs(stato[i] - stato[j]) == abs(i - j):
                    #print(f"stessa diagonale {stato[i]} e {stato[j]}")
                    costo +=1 
        return costo
    
    # genero i vicini
    def genera_vicini(self,stato: list):
        vicini = list()
        n = len(stato)
        for c in range(0,n):
            riga = stato[c]
            for r in range(0,n):
                if r != riga: # sposta una regina in una riga diversa rispetto a quella in cui sta ora
                    nuovo_stato = stato.copy() # non modifichiamo lo stato originale
                    nuovo_stato[c] = r
                    vicini.append(nuovo_stato)
        return vicini

    # funzione per mostrare lo stato della scacchiera
    def print_schacchiera(self, stato: list):
        n = self.d
        for r in range(n):
            for c in range(n):
                if stato[c] == r:
                    print("1", end=" ")
                else:
                    print("0", end=" ")
            print()
                

        

#a = Nqueens(3)
#s = a.random_state()
#print(s)
#a.print_schacchiera(s)
#vicini = a.genera_vicini(s)
#for v in range(len(vicini)):
    #print(f"stato {vicini[v]}\nCosto: {a.costo(vicini[v])}\n")
#c = a.costo(s)
#print(c)
#print(s)



# Colonna
# 0  1  2  3  4  5  6  7
#[7, 2, 2, 1, 3, 1, 3, 2]        
# regina -> 1, vuoto -> 0
#     0 1 2 3 4 5 6 7
#     - - - - - - - -
# 0 - 0 0 0 0 0 0 0 0  
# 1 - 0 0 0 1 0 1 0 0
# 2 - 0 1 1 0 0 0 0 1
# 3 - 0 0 0 0 1 0 1 0
# 4 - 0 0 0 0 0 0 0 0
# 5 - 0 0 0 0 0 0 0 0
# 6 - 0 0 0 0 0 0 0 0
# 7 - 1 0 0 0 0 0 0 0
# costo = 2 

# diagonale
# colonna 2 e 3 , riga 1 e 2 ,  abs(2-3) == abs(1-2) 
