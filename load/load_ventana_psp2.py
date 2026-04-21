from PyQt5 import QtWidgets,uic
from ejercicios.psp.psp2 import CalcularPsp2

class VentanaPsp2(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_2.ui",self)
        self.show()
        
        self.boton_calcularP.clicked.connect(self.botonCalcularClick)
     
        
    def botonCalcularClick(self):
        x = float(self.edit_x.text())
        dof = int(self.edit_dof.text())
        n = int(self.edit_n.text())
        
        cal = CalcularPsp2(x,dof,n)
        cal.calcular2()
        
        # Mostrar resultados en tus labels
        self.label_p.setText(str(f"{cal.p:.5f}"))
            
