import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog

class GraphicMethod():
    def __init__(self):
        self.x1_bounds = (0, None)
        self.x2_bounds = (0, None)
        self.x1 = np.linspace(0, 60, 10000)

    def plot_constraints(self, constraints_arr, results_arr, operators):
        for i in range(len(constraints_arr)):
            if operators[i] == '<=':
                # Correct formula: ax1 + bx2 <= c → x2 <= (c - ax1)/b
                plt.plot(self.x1, (results_arr[i] - constraints_arr[i][0]*self.x1)/constraints_arr[i][1], 
                        label=f'{constraints_arr[i][0]}x1 + {constraints_arr[i][1]}x2 <= {results_arr[i]}')
            elif operators[i] == '>=':
                plt.plot(self.x1, (results_arr[i] - constraints_arr[i][0]*self.x1)/constraints_arr[i][1], 
                        label=f'{constraints_arr[i][0]}x1 + {constraints_arr[i][1]}x2 >= {results_arr[i]}')
            elif operators[i] == '=':
                plt.plot(self.x1, (results_arr[i] - constraints_arr[i][0]*self.x1)/constraints_arr[i][1], 
                        label=f'{constraints_arr[i][0]}x1 + {constraints_arr[i][1]}x2 = {results_arr[i]}')
    
    def shade_constraints(self, constraints_arr, results_arr, operators):
        for i in range(len(constraints_arr)):
            if operators[i] == '<=':
                # Correct formula for shading: ax1 + bx2 <= c → x2 <= (c - ax1)/b
                y_constraint = (results_arr[i] - constraints_arr[i][0]*self.x1)/constraints_arr[i][1]
                plt.fill_between(self.x1, 0, y_constraint, where=(y_constraint >= 0) & (self.x1 >= 0), alpha=0.1) 
            elif operators[i] == '>=':
                y_constraint = (results_arr[i] - constraints_arr[i][0]*self.x1)/constraints_arr[i][1]
                plt.fill_between(self.x1, 0, y_constraint, where=(y_constraint >= 0) & (self.x1 >= 0), alpha=0.1)
            elif operators[i] == '=':
                # For equalities, no shading, just draw the line
                pass
        
    def solve_simplex(self, constraints_arr, results_arr, objective_function_arr):
        c = objective_function_arr
        A = constraints_arr
        b = results_arr
        res = linprog(c, A_ub=A, b_ub=b, bounds=(self.x1_bounds, self.x2_bounds), method='simplex')
        return res
    
    def plot_solution(self, res):
        optimal_vertex = (res.x[0], res.x[1])
        plt.plot(optimal_vertex[0], optimal_vertex[1], 'ro', markersize=10)
        plt.show()

    def show_result(self, res):
        print('El máximo se alcanza en x1 = ', res.x[0], 'y x2 = ',res.x[1], 'con un valor de ', -res.fun)

    def plot_all(self, constraints_arr, results_arr, operators, objective_function_arr):
        self.plot_constraints(constraints_arr, results_arr, operators)
        self.shade_constraints(constraints_arr, results_arr, operators)
        res = self.solve_simplex(constraints_arr, results_arr, objective_function_arr)
        self.plot_solution(res)
        plt.xlim(self.x1_bounds)
        plt.ylim(self.x2_bounds)
        plt.xlabel('x1')
        plt.ylabel('x2')
        plt.legend()
        plt.show()
        return res
        
