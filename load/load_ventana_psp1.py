from PyQt5 import QtWidgets,uic
from ejercicios.psp.psp1 import CalcularPsp1

class VentanaPsp1(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_psp_1.ui",self)
        self.show()
        
        self.boton_caso1.clicked.connect(self.caso1)
        self.boton_caso2.clicked.connect(self.caso2)
        self.boton_caso3.clicked.connect(self.caso3)
        self.boton_caso4.clicked.connect(self.caso4)
    
        self.boton_calcular.clicked.connect(self.botonCalcularClick)
     
        
    def botonCalcularClick(self):
        xk = int(self.edit_xk.text())
        
        cal = CalcularPsp1(xk,self.list_x,self.list_y)
        cal.calcular()
        
        # Mostrar resultados en tus labels
        self.label_B1.setText(str(f"{cal.B1:.4f}"))
        self.label_B0.setText(str(f"{cal.B0:.4f}"))
        self.label_r.setText(str(f"{cal.r:.4f}"))
        self.label_r2.setText(str(f"{cal.r2:.4f}"))
        self.label_yk.setText(str(f"{cal.yk:.4f}"))
        
        # graficar DESDE la ventana
        self.graficar(self.list_x, self.list_y, cal.B0, cal.B1)
        
    
        
    def caso1(self):
        self.list_x =[130,650,99,150,128,302,95,945,368,961]
        self.list_y=[186,699,132,272,291,331,199,1890,788,1601]
        
    def caso2(self):
        self.list_x = [130,650,99,150,128,302,95,945,368,961]
        self.list_y= [15,69.9,6.5,22.4,28.4,65.9,19.4,198.7,38.8,138.2]
        
    def caso3(self):
        self.list_x = [163,765,141,166,137,355,136,1206,433,1130]
        self.list_y= [186,699,132,272,291,331,199,1890,788,1601]
        
    def caso4(self):
        self.list_x = [163,765,141,166,137,355,136,1206,433,1130]
        self.list_y= [15,69.9,6.5,22.4,28.4,65.9,19.4,198.7,38.8,138.2]
        
    def graficar(self, x_vals, y_vals,B0,B1):
        from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
        from matplotlib.figure import Figure
        # Crear figura
        self.fig = Figure()
        self.canvas = FigureCanvas(self.fig)

        # Limpiar layout si ya hay gráfica
        if self.grafica_widget.layout() is not None:
            for i in reversed(range(self.grafica_widget.layout().count())):
                self.grafica_widget.layout().itemAt(i).widget().setParent(None)
        else:
            from PyQt5.QtWidgets import QVBoxLayout
            self.grafica_widget.setLayout(QVBoxLayout())

        self.grafica_widget.layout().addWidget(self.canvas)

        ax = self.fig.add_subplot(111)

        # Puntos reales
        ax.scatter(x_vals, y_vals, color='purple', label='Datos')

        # Línea de regresión
        x_line = sorted(x_vals)
        y_line = [B0 + B1 * x for x in x_line]

        ax.plot(x_line, y_line, color='violet', label='Regresión')

        ax.set_title("Regresión Lineal")
        ax.legend()
        ax.set_facecolor("#f5f0fa")
        self.fig.patch.set_facecolor("#f5f0fa")

        self.canvas.draw()