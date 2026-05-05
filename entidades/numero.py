import random

class Numero:

    def __init__(self, cantidad_del_premio, premio1, premio2, premio3):
        self.cantidad_del_premio = cantidad_del_premio
        self.premio1 = premio1
        self.premio2 = premio2
        self.premio3 = premio3
        self.ganador = 0

    def sorteo_aleatorio(self) -> bool:
        numeros = [1,2,3,4,5,6,7,8,9,10,
                    11,12,13,14,15,16,17,18,19,20,
                    21,22,23,24,25,26,27,28,29,30,
                    31,32,33,34,35,36,37,38,39,40,
                    41,42,43,44,45,46,47,48,49,50,
                    51,52,53,54,55,56,57,58,59,60,
                    61,62,63,64,65,66,67,68,69,70,
                    71,72,73,74,75,76,77,78,79,80,
                    81,82,83,84,85,86,87,88,89,90,
                    91,92,93,94,95,96,97,98,99,100]

        numero_escogido = random.choice(numeros)
        self.ganador = numero_escogido
        return self.premio1, self.premio2, self.premio3
    
    
    def ganador_premio(self):
        if self.ganador == self.premio1:
            return self.cantidad_del_premio * 0.100
        
        if self.ganador == self.premio2:
            return self.cantidad_del_premio * 0.50
    
        if self.ganador == self.premio3:
            return self.cantidad_del_premio * 0.20
    
        