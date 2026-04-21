
from PyQt5 import QtWidgets,uic
#Referencia a la clase
from load.load_ventana_psp1 import VentanaPsp1
from load.load_ventana_psp2 import VentanaPsp2


class MenuPricipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        #Llamar a la interfaz del menu
        uic.loadUi("gui/ventana_menu.ui",self)
        self.showMaximized()
        
        #Llamar a la ventana psp1
        self.actionPSP_1.triggered.connect(self.ingresarPsp1)
        #Llamar a la ventana psp2
        self.actionPSP_2.triggered.connect(self.ingresarPsp2)
        
        
        self.actionSalir.triggered.connect(self.salir)
        
        
    def ingresarPsp1(self):
        #Crear objeto de la clase ventanaCalculadora
        vp1 = VentanaPsp1()
        #abrir la ventana
        vp1.exec()
        
    def ingresarPsp2(self):
        #Crear objeto de la clase ventanaCalculadora
        vp2 = VentanaPsp2()
        #abrir la ventana
        vp2.exec()
        
    def salir(self):
        self.close()