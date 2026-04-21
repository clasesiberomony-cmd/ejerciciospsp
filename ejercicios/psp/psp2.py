

import math

class CalcularPsp2(object):
    def __init__(self,x,dof,n):
        self.x = x
        self.dof = dof
        self.n = n
        self.w = 0
        self.error = 0
        self.tol = 0.00001
        self.xi = 0
        self.termino = 0
        self.sumaf = 0
        self.p = 0
        self.p_ant = 0

    def fx(self):
        return math.gamma((self.dof+1)/2)/((self.dof*math.pi)**0.5*math.gamma(self.dof/2))*(1+self.xi**2/self.dof)**(-(self.dof+1)/2)
    #sc.gamma((dof+1)/2)/    ((dof*np.pi)**0.5*             sc.gamma(dof/2))*       (1+x**2/dof)           **(-(dof+1)/2)
    #(math.gamma((self.dof+1)/2))/(((self.dof*math.pi)**(1/2))*math.gamma(self.dof/2)) * (1+(self.xi**2/self.dof))**-(self.dof+1)/2

  
    def calcular2(self):
        num_seg = self.n
        while True:
            #aquí el proceso para calcular p y error
            self.w = self.x / num_seg
            self.termino = self.fx()
                              
            self.sumaf = self.termino
            
            for i in range(1,num_seg):
                self.xi = i * self.w
                self.termino = self.fx()
                if i % 2 == 0:
                    self.sumaf += self.termino * 2
                else:
                    self.sumaf += self.termino * 4
            
            self.xi = self.x
            self.termino = self.fx()
            self.sumaf += self.termino
            
            self.p = self.w/3*(self.sumaf)
            self.error = math.fabs(self.p - self.p_ant)
            if self.error < self.tol:
                break
            else:
                self.p_ant = self.p
                num_seg = num_seg * 2
                    
        
        

        

        


    