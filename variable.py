from tablero import *

CONTADOR_BK=0
CONTADOR_FC=0
CONTADOR_AC3=0

class Variable:
    def __init__(self, fila, columna, valor='0'):
        self.fila = fila
        self.columna = columna
        self.valor = valor
        
        if valor == '0':    
            self.dominio = [str(i) for i in range(1, 10)] # rango del 1 al 9
        else:
            self.dominio = [valor] # si ya hay valor será el propio nº el dominio
            
        self.poda = [] # lista de tuplas (valor, (fila, columna))
    
    def __str__(self):
        return f"Variable(fila={self.fila}, columna={self.columna}, valor={self.valor}, dominio={self.dominio})"


def inicializar_variables(tablero):
    lista = []
    for i in range(9):
        for j in range(9):
            valor = tablero.getCelda(i, j) # obtiene el valor inicial del tablero
            variable = Variable(i, j, valor) # crea la variable con su valor
            lista.append(variable)
    return lista

def buscar_vacia(lista):
    for var in lista:
        if var.valor == '0':
            return var
    return None
    
def es_valido(lista, num, f, c):
    for var in lista: # Check Fila
        if var.fila == f and var.valor == num:
            return False

    for var in lista: # Check Fila
        if var.columna == c and var.valor == num:
            return False
        
    # Check Subcuadro 3x3
    fila_cuadro = (f // 3) * 3
    columna_cuadro = (c // 3) * 3
    
    for var in lista:
        if fila_cuadro <= var.fila < fila_cuadro + 3 and columna_cuadro <= var.columna < columna_cuadro + 3:
            if var.valor == num:
                return False
            
    return True # Pasó todas las restricciones

def backtracking(lista, tablero, CONTADOR_BK):
    CONTADOR_BK+=1
    actual = buscar_vacia(lista) # almacena la casilla vacia
    
    if not actual:
        return True # sudoku resuelto
    
    f, c = actual.fila, actual.columna
    
    for num in actual.dominio:
        if es_valido(lista, num, f, c):
            actual.valor = num
            tablero.setCelda(f, c, num)
            
            if backtracking(lista, tablero, CONTADOR_BK):
                return True
            else:
                actual.valor = '0'
                tablero.setCelda(f, c, '0')
                
    return False


def podar(lista, variable, num):
    f, c = variable.fila, variable.columna
    
    for var in lista:
        if var.valor == '0':
            if var.fila == f or var.columna == c or ((var.fila // 3 == f // 3) and (var.columna // 3 == c // 3)):
                if num in var.dominio:
                    var.dominio.remove(num)
                    var.poda.append((num, (f, c)))
                    
                    if not var.dominio:
                        return False
    
    return True

def restaurar(lista, casilla):
    f, c = casilla
    
    for var in lista:
        restaurados = [p for p in var.poda if p[1] == (f, c)]
        for (valor, _) in restaurados:
            if valor not in var.dominio:
                var.dominio.append(valor)
                        
        var.poda = [p for p in var.poda if p[1] != (f, c)]

def forward_checking(lista, tablero, CONTADOR_FC):
    CONTADOR_FC+=1
    actual = buscar_vacia(lista) # almacena la casilla vacia
    
    if not actual:
        return True
    
    f, c = actual.fila, actual.columna
    
    for num in actual.dominio[:]: # se crea una copia para iterar por si se modifica
        if es_valido(lista, num, f, c):
            actual.valor = num
            tablero.setCelda(f, c, num)
            
            if podar(lista, actual, num):
                if forward_checking(lista, tablero, CONTADOR_FC):
                    return True

            restaurar(lista, (f, c))
            actual.valor = '0'
            tablero.setCelda(f, c, '0')
            
    return False   
    
def recortar_variables(tablero):
    lista = []
    for i in range(9):
        for j in range(9):
            valor = tablero.getCelda(i, j) # obtiene el valor inicial del tablero
            variable = Variable(i, j, valor) # crea la variable con su valor
            lista.append(variable)
    return lista