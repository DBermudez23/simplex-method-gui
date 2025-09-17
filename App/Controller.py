import numpy as np
import re
from .graphicMethod import GraphicMethod

class Controller():
    def __init__(self):
        # Instantiate the GraphicMethod class
        self.graphic_method = GraphicMethod()
        self.constraints_number = 0
        self.constraints_arr = np.zeros((self.constraints_number, 2))
        self.results_arr = np.zeros(self.constraints_number)
        self.operators = [None] * self.constraints_number
        self.originals = [None] * self.constraints_number
        self.objective_function_arr = np.zeros((self.constraints_number, 2))
    
    def format_constraint(self, s):
        '''
        Formats a constraint in the format "ax1 + bx2 <= c"
        '''
        s = s.replace(" ", "")  # Remove spaces
        # Use regular expression that prioritizes two-character operators
        match = re.match(r'(.+?)(<=|>=|=)(.+)', s)
        if not match:
            raise ValueError("Invalid constraint format")
        left, op, right = match.groups()
        
        # Verify that the operator is valid
        if op not in ['<=', '>=', '=']:
            raise ValueError("Invalid operator. Use <=, >= or =")
            
        coeffs = {'x1': 0.0, 'x2': 0.0}
        terms = re.findall(r'([+-]?)(\d*\.?\d*)(x1|x2)', left)
        for sign, num, var in terms:
            coeff = float(num) if num else 1.0
            if sign == '-':
                coeff = -coeff
            coeffs[var] += coeff
        try:
            rhs = float(right)
        except ValueError:
            raise ValueError("The right-hand side must be a number")
        return coeffs['x1'], coeffs['x2'], op, rhs

    def format_objective_function(self, s):
        '''
        Formats an objective function in the format "ax1 + bx2"
        Returns coefficients with opposite sign for maximization (simplex method)
        '''
        s = s.replace(" ", "")  # Remove spaces
        
        coeffs = {'x1': 0.0, 'x2': 0.0}
        terms = re.findall(r'([+-]?)(\d*\.?\d*)(x1|x2)', s)
        
        if not terms:
            raise ValueError("Invalid objective function format. Use format: ax1 + bx2")
            
        for sign, num, var in terms:
            coeff = float(num) if num else 1.0
            if sign == '-':
                coeff = -coeff
            coeffs[var] += coeff
            
        # Return coefficients with opposite sign for maximization
        return -coeffs['x1'], -coeffs['x2']


    def confirm_constraint(self, i, input_widget, button, constraint_confirmed_callback=None):
        '''
        Confirms each constraint one by one depending 
        on the number of constraints the user entered
        '''
        constraint = input_widget.text()
        if not constraint:
            print("Error: Enter a valid constraint")
            input_widget.setStyleSheet("border: 2px solid red;")
            input_widget.setPlaceholderText("Error: Enter a valid constraint")
            input_widget.clear()
            return
        self.originals[i] = constraint  # Save original input
        try:
            c1, c2, op, rhs = self.format_constraint(constraint)
            self.constraints_arr[i] = [c1, c2]
            self.operators[i] = op
            self.results_arr[i] = rhs
            input_widget.setEnabled(False)
            button.setEnabled(False)
            button.setText("Confirmed")
            print(self.constraints_arr)
            print(self.results_arr)
            print(self.operators)
            
            # Notify that a constraint was confirmed
            if constraint_confirmed_callback:
                constraint_confirmed_callback()
                
        except ValueError as e:
            # Handle error, for example, show QMessageBox (optional)
            pass  # For now, just pass; you can add UI feedback

    def confirm_objective_function(self, input_widget):
        '''
        Confirms the objective function entered by the user
        '''
        objective_function = input_widget.text()
        if not objective_function:
            print("Error: Enter a valid objective function")
            input_widget.setStyleSheet("border: 2px solid red;")
            input_widget.setPlaceholderText("Error: Enter a valid objective function")
            input_widget.clear()
            return
            
        try:
            c1, c2 = self.format_objective_function(objective_function)
            self.objective_function_arr = np.array([c1, c2])
            input_widget.setEnabled(False)
            print(f"Objective function confirmed: {self.objective_function_arr}")
            return True
        except ValueError as e:
            print(f"Error: {e}")
            input_widget.setStyleSheet("border: 2px solid red;")
            return False

    def plot_all(self):
        res = self.graphic_method.plot_all(self.constraints_arr, self.results_arr, self.operators, self.objective_function_arr)
        return res