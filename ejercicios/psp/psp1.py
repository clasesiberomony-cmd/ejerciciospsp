

import math

class CalcularPsp1(object):
    def __init__(self,xk,plistax,plistay):
        self.xk = xk
        self.listax = plistax
        self.listay = plistay
        self.yk = 0

  

    def calcular(self):
        n = len(self.listax)

        if n == 0 or n != len(self.listay):
            print("Las listas deben tener el mismo tamaño y no estar vacías")
            return

        sum_x = 0
        sum_y = 0
        sum_xy = 0
        sum_x2 = 0
        sum_y2 = 0
        
        for i in range(n):
            sum_x += self.listax[i]
            sum_y += self.listay[i]
            sum_xy += self.listax[i] * self.listay[i]
            sum_x2 += self.listax[i] ** 2
            sum_y2 += self.listay[i] ** 2

        # Calcular B1
        numerador = (n * sum_xy) - (sum_x * sum_y)
        denominador = (n * sum_x2) - (sum_x ** 2)

        if denominador == 0:
            print("Error en cálculo (división por cero)")
            return

        self.B1 = numerador / denominador

        # Calcular B0
        x_prom = sum_x / n
        y_prom = sum_y / n
        self.B0 = y_prom - (self.B1 * x_prom)

        # Calcular r
        denom_r = math.sqrt((n * sum_x2 - sum_x**2) * (n * sum_y2 - sum_y**2))

        if denom_r == 0:
            print("Error en correlación")
            return

        self.r = numerador / denom_r
        self.r2 = self.r ** 2
        
        #Calcular yk
        self.yk = self.B0 + self.B1 * self.xk

        


    