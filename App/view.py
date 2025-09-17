import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QFrame,
    QVBoxLayout, QFormLayout, QLineEdit, QHBoxLayout
)
from PySide6.QtCore import Qt
import numpy as np
import re
from .Controller import Controller 

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        # Instanciamos el controlador
        self.controller = Controller()
        # Configuramos la ventana
        self.setWindowTitle("Metodo Grafico")
        self.resize(800, 600)
        self.numero_restricciones = 0
        # Array para almacenar las restricciones (coeficientes de x1 y x2)
        self.restriccionesArr = np.zeros((self.numero_restricciones, 2))
        # Array para almacenar los resultados (lado derecho de la restricción)
        self.resultadosArr = np.zeros(self.numero_restricciones)
        # Lista para almacenar los operadores (<=, >=, =)
        self.operadores = [None] * self.numero_restricciones
        # Lista para almacenar las entradas originales
        self.originales = [None] * self.numero_restricciones
        # Array para almacenar la funcion objetivo
        self.funcionObjetivoArr = np.zeros((self.numero_restricciones, 2))

        self.init_ui()

    def init_ui(self):
        # Frame inicial (puede ocultarse luego)
        self.inicio = QFrame()
        self.inicio.setFixedSize(400, 200)

        # Título
        self.title_label = QLabel("Metodo Grafico")
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; margin:0; padding:0;")

        # Botón
        self.startButton = QPushButton("Iniciar")
        self.startButton.setFixedSize(100, 40)
        self.startButton.clicked.connect(self.request_constraints)
        self.startButton.setStyleSheet("border: 2px solid #770000; border-radius: 5px;")
        self.startButton.setCursor(Qt.PointingHandCursor)

        # Guardamos inner_layout como atributo para poder modificarlo desde otros métodos
        self.inner_layout = QVBoxLayout()
        self.inner_layout.setContentsMargins(0, 0, 0, 0)
        self.inner_layout.setSpacing(10)                 # espacio entre title / frame / boton
        self.inner_layout.addWidget(self.title_label, alignment=Qt.AlignCenter)
        self.inner_layout.addWidget(self.inicio, alignment=Qt.AlignCenter)
        self.inner_layout.addWidget(self.startButton, alignment=Qt.AlignCenter)

        # Layout principal (centrado verticalmente)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.addStretch()
        main_layout.addLayout(self.inner_layout)
        main_layout.addStretch()

    def request_constraints(self):
        '''
        Layout para solicitar el número de restricciones
        '''
        self.inicio.hide()
        self.startButton.hide()

        # Cambia título
        self.title_label.setText("Restricciones")

        #Nuevo boton
        self.RestrictedButton = QPushButton("Confirmar")
        self.RestrictedButton.setStyleSheet("border: 2px solid #770000; border-radius: 5px;")
        self.RestrictedButton.setFixedSize(100, 40)
        self.RestrictedButton.setCursor(Qt.PointingHandCursor)
        self.RestrictedButton.clicked.connect(self.confirm_constraints)
        
        # Si ya existe un frame de restricciones, lo eliminamos para evitar duplicados
        if hasattr(self, "restricciones"):
            self.inner_layout.removeWidget(self.constraints)
            self.constraints.deleteLater()

        # Nuevo frame de restricciones
        self.constraints = QFrame()
        self.constraints.setFixedWidth(400)
        # Estilos: background, borde, y reglas para QLabel/QLineEdit dentroInicio
        self.constraints.setStyleSheet("""
            QLabel { margin: 0px; padding: 0px; }
            QLineEdit { padding: 4px; margin: 0px; min-height: 22px; border: 0.5px solid #770000; border-radius: 5px; }
        """)

        # Usamos QFormLayout para alinear etiqueta + input y controlar spacing/margins
        form = QFormLayout()
        form.setContentsMargins(8, 8, 8, 8)   # márgenes dentro del frame
        form.setHorizontalSpacing(8)          # separación horizontal entre label y input
        form.setVerticalSpacing(4)            # separación vertical entre filas

        label = QLabel("Número de restricciones:")
        label.setStyleSheet("margin:0; padding:0;")   # asegurar que no aporte espacio extra
        self.input_constraint = QLineEdit()
        self.input_constraint.setPlaceholderText("Ingrese el número de restricciones:")
        self.input_constraint.setFixedWidth(210)     # ajustar ancho del input
        
        form.addRow(label, self.input_constraint)
        self.constraints.setLayout(form)

        # Insertamos el frame justo después del título (posición 1)
        self.inner_layout.insertWidget(1, self.constraints, alignment=Qt.AlignCenter)
        # Agregar el botón confirmar después del frame
        self.inner_layout.insertWidget(2, self.RestrictedButton, alignment=Qt.AlignCenter)

    def confirm_constraints(self):
        '''
        Función para confirmar el número de restricciones
        '''
        # Capturar el valor del input
        numero_restricciones_texto = self.input_constraint.text()
        
        # Validar que sea un número válido
        try:
            self.numero_restricciones = int(numero_restricciones_texto)
            if self.numero_restricciones <= 0:
                raise ValueError("El número debe ser positivo")

            # Redimensionar los arrays con el número correcto de restricciones en el controlador
            self.controller.constraints_number = self.numero_restricciones
            self.controller.constraints_arr = np.zeros((self.numero_restricciones, 2))
            self.controller.results_arr = np.zeros(self.numero_restricciones)
            self.controller.operators = [None] * self.numero_restricciones
            self.controller.originals = [None] * self.numero_restricciones
            
            # Ocultar el frame de restricciones y el botón
            self.constraints.hide()
            self.RestrictedButton.hide()
            
            self.show_constraints_form()
            
        except ValueError:
            # Si no es un número válido, mostrar mensaje de error
            print("Error: Ingrese un número válido mayor que 0")
            self.input_constraint.setStyleSheet("border: 2px solid red;")
            self.input_constraint.setPlaceholderText("Error: Ingrese un número válido")
            self.input_constraint.clear()


    def show_constraints_form(self):
        '''
        Layout para mostrar el formulario de restricciones
        '''
        self.title_label.setText(f"Ingrese las {self.numero_restricciones} restricciones:")
        self.constraints.hide()
        self.RestrictedButton.hide()

        self.formRestricciones = QFrame()
        self.formRestricciones.setFixedWidth(400)
        # Estilos: background, borde, y reglas para QLabel/QLineEdit dentroInicio
        self.formRestricciones.setStyleSheet("""
            QLabel { margin: 0px; padding: 0px; }
            QLineEdit { padding: 4px; margin: 0px; min-height: 22px; border: 0.5px solid #770000; border-radius: 5px; }
            QLineEdit:hover { 
                border: 2px solid red; 
                background-color: #050505;
            }
        """)

        formRestricciones = QFormLayout()
        formRestricciones.setContentsMargins(8, 8, 8, 8)   # márgenes dentro del frame
        formRestricciones.setHorizontalSpacing(8)          # separación horizontal entre label y input
        formRestricciones.setVerticalSpacing(4)            # separación vertical entre filas

        # Crear inputs y botones para cada restricción
        for i in range(self.numero_restricciones):
            label = QLabel(f"Restricción {i+1}:")
            label.setStyleSheet("margin:0; padding:0;")
            input_restriccion = QLineEdit()
            input_restriccion.setPlaceholderText(f"Ej: 2x1 + 3x2 <= 10")
            botonRestriccion = QPushButton("Confirmar")
            botonRestriccion.setStyleSheet("border: 1px solid #770000; border-radius: 5px; padding: 5px;")
            botonRestriccion.setCursor(Qt.PointingHandCursor)
            botonRestriccion.clicked.connect(lambda checked, idx=i, 
                                             inp=input_restriccion, 
                                             btn=botonRestriccion: self.controller.confirm_constraint(idx, inp, btn, self.on_constraint_confirmed))
            
            hbox = QHBoxLayout()
            hbox.setContentsMargins(0, 0, 0, 0)
            hbox.setSpacing(8)
            hbox.addWidget(input_restriccion)
            hbox.addWidget(botonRestriccion)
            
            formRestricciones.addRow(label, hbox)
        
        self.confirmarRestriccionesButton = QPushButton("Continuar")
        self.confirmarRestriccionesButton.setStyleSheet("border: 2px solid #770000; border-radius: 5px; padding: 5px;")
        self.confirmarRestriccionesButton.setCursor(Qt.PointingHandCursor)
        self.confirmarRestriccionesButton.setEnabled(False)  # Inicialmente deshabilitado
        self.confirmarRestriccionesButton.clicked.connect(self.request_objective_function)
        
        # Contador para rastrear restricciones confirmadas
        self.restricciones_confirmadas = 0
    
        self.formRestricciones.setLayout(formRestricciones)
    
        self.inner_layout.insertWidget(1, self.formRestricciones, alignment=Qt.AlignCenter)
        self.inner_layout.insertWidget(2, self.confirmarRestriccionesButton, alignment=Qt.AlignCenter)

    def on_constraint_confirmed(self):
        '''
        Callback que se ejecuta cuando se confirma una restricción
        '''
        self.restricciones_confirmadas += 1
        
        # Habilitar botón "Continuar" solo cuando todas las restricciones estén confirmadas
        if self.restricciones_confirmadas >= self.numero_restricciones:
            self.confirmarRestriccionesButton.setEnabled(True)
            self.confirmarRestriccionesButton.setStyleSheet("border: 2px solid #770000; border-radius: 5px; padding: 5px;")
            self.confirmarRestriccionesButton.setCursor(Qt.PointingHandCursor)


    def request_objective_function(self):
        '''
        Esta función solicita la función objetivo al usuario
        '''
        self.inner_layout.removeWidget(self.formRestricciones)
        self.formRestricciones.deleteLater()
        self.inner_layout.removeWidget(self.confirmarRestriccionesButton)
        self.confirmarRestriccionesButton.deleteLater()
        self.buttonInicio.hide()
        
        self.title_label.setText("Función objetivo")
        self.funcionObjetivo = QFrame()
        self.funcionObjetivo.setFixedWidth(400)
        self.funcionObjetivo.setStyleSheet("""
            QLabel { margin: 0px; padding: 0px; }
            QLineEdit { padding: 4px; margin: 0px; min-height: 22px; border: 0.5px solid #770000; border-radius: 5px; }
            QLineEdit:hover { 
                border: 2px solid red; 
                background-color: #050505;
            }
        """)

        # Layout del frame de función objetivo
        funcionObjetivoLayout = QVBoxLayout()
        funcionObjetivoLayout.setContentsMargins(8, 8, 8, 8)
        funcionObjetivoLayout.setSpacing(8)
        
        label_objetivo = QLabel("Ingrese la función objetivo:")
        label_objetivo.setStyleSheet("margin:0; padding:0;")
        
        self.inputFuncionObjetivo = QLineEdit()
        self.inputFuncionObjetivo.setPlaceholderText("Ej: 2x1 + 3x2 (Maximizar)")
        
        funcionObjetivoLayout.addWidget(label_objetivo)
        funcionObjetivoLayout.addWidget(self.inputFuncionObjetivo)
        
        self.funcionObjetivo.setLayout(funcionObjetivoLayout)
        
        self.confirmarFuncionObjetivoBoton = QPushButton("Confirmar")
        self.confirmarFuncionObjetivoBoton.setStyleSheet("border: 2px solid #770000; border-radius: 5px; padding: 5px;")
        self.confirmarFuncionObjetivoBoton.setCursor(Qt.PointingHandCursor)
        self.confirmarFuncionObjetivoBoton.clicked.connect(self.confirm_and_plot)

        self.inner_layout.insertWidget(1, self.funcionObjetivo, alignment=Qt.AlignCenter)
        self.inner_layout.insertWidget(2, self.confirmarFuncionObjetivoBoton, alignment=Qt.AlignCenter)
        
    def confirm_and_plot(self):
        # Confirmar función objetivo primero
        if self.controller.confirm_objective_function(self.inputFuncionObjetivo):
            # Si se confirmó correctamente, mostrar solución
            self.show_solution()
    
    def show_solution(self):
        # Ocultar elementos anteriores
        self.funcionObjetivo.hide()
        self.confirmarFuncionObjetivoBoton.hide()
        
        # Cambiar título
        self.title_label.setText("Solución del Problema")
        
        # Obtener resultado del método simplex
        res = self.controller.plot_all()
        
        # Crear frame de solución
        self.solucionFrame = QFrame()
        self.solucionFrame.setFixedWidth(500)
        self.solucionFrame.setStyleSheet("""
            QFrame {
                background-color: #f8f8f8;
                border: 2px solid #770000;
                border-radius: 10px;
                padding: 15px;
            }
            QLabel {
                margin: 5px;
                padding: 5px;
                font-size: 14px;
            }
            .resultado {
                font-weight: bold;
                font-size: 16px;
                color: #770000;
            }
            .detalle {
                color: #333333;
            }
        """)
        
        # Layout de la solución
        solucionLayout = QVBoxLayout()
        solucionLayout.setSpacing(10)
        
        # Título de resultados
        titulo_resultado = QLabel("📊 Resultados de la Optimización")
        titulo_resultado.setStyleSheet("font-size: 18px; font-weight: bold; color: #770000; text-align: center;")
        titulo_resultado.setAlignment(Qt.AlignCenter)
        
        # Valores óptimos
        x1_optimo = round(res.x[0], 4)
        x2_optimo = round(res.x[1], 4)
        valor_optimo = round(-res.fun, 4)
        
        # Labels de resultados
        resultado_principal = QLabel(f"🎯 Valor Máximo: {valor_optimo}")
        resultado_principal.setProperty("class", "resultado")
        
        punto_optimo = QLabel(f"📍 Punto Óptimo: x₁ = {x1_optimo}, x₂ = {x2_optimo}")
        punto_optimo.setProperty("class", "detalle")
        
        # Información adicional
        if res.success:
            estado = QLabel("✅ Solución encontrada exitosamente")
            estado.setStyleSheet("color: green; font-weight: bold;")
        else:
            estado = QLabel("❌ No se pudo encontrar solución")
            estado.setStyleSheet("color: red; font-weight: bold;")
        
        # Resumen de restricciones
        resumen_restricciones = QLabel(f"📋 Restricciones evaluadas: {self.controller.constraints_number}")
        resumen_restricciones.setProperty("class", "detalle")
        
        # Función objetivo
        coef_x1 = -self.controller.objective_function_arr[0]  # Volver al signo original
        coef_x2 = -self.controller.objective_function_arr[1]  # Volver al signo original
        funcion_obj = QLabel(f"📈 Función Objetivo: Z = {coef_x1}x₁ + {coef_x2}x₂")
        funcion_obj.setProperty("class", "detalle")
        
        # Agregar elementos al layout
        solucionLayout.addWidget(titulo_resultado)
        solucionLayout.addWidget(resultado_principal)
        solucionLayout.addWidget(punto_optimo)
        solucionLayout.addWidget(estado)
        solucionLayout.addWidget(funcion_obj)
        solucionLayout.addWidget(resumen_restricciones)
        
        # Botón para nuevo problema
        self.nuevoProblemaBtn = QPushButton("🔄 Resolver Nuevo Problema")
        self.nuevoProblemaBtn.setStyleSheet("""
            QPushButton {
                background-color: #770000;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #990000;
            }
        """)
        self.nuevoProblemaBtn.setCursor(Qt.PointingHandCursor)
        self.nuevoProblemaBtn.clicked.connect(self.restart_application)
        
        solucionLayout.addWidget(self.nuevoProblemaBtn, alignment=Qt.AlignCenter)
        
        self.solucionFrame.setLayout(solucionLayout)
        
        # Mostrar en la ventana
        self.inner_layout.insertWidget(1, self.solucionFrame, alignment=Qt.AlignCenter)
    
    def restart_application(self):
        # Limpiar layout
        self.solucionFrame.hide()
        self.inner_layout.removeWidget(self.solucionFrame)
        self.solucionFrame.deleteLater()
        
        # Reiniciar controlador
        self.controller = Controller()
        
        # Volver al inicio
        self.title_label.setText("Metodo Grafico")
        self.inicio.show()
        self.buttonInicio.show()
    
            
