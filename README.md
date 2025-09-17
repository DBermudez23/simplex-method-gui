# 🎯 Linear Programming Visualizer

Interactive Linear Programming Visualizer - A Python GUI application for solving and visualizing linear programming problems using the graphical method and simplex algorithm. Built with PySide6, matplotlib, and scipy for educational purposes.

## 📋 Features

- **Interactive GUI**: User-friendly interface built with PySide6
- **Constraint Input**: Easy input of linear constraints with validation
- **Objective Function**: Support for maximization problems
- **Graphical Visualization**: Real-time plotting of constraints and feasible regions
- **Simplex Algorithm**: Automatic optimal solution calculation
- **Solution Display**: Clear presentation of optimal values and vertex coordinates
- **Step-by-Step Process**: Guided workflow from problem input to solution

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/linear-programming-visualizer.git
cd linear-programming-visualizer
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

```bash
python main.py
```

## 📦 Dependencies

- **PySide6**: GUI framework
- **matplotlib**: Plotting and visualization
- **scipy**: Scientific computing and optimization
- **numpy**: Numerical computations

## 🎮 How to Use

1. **Start the Application**: Run `python main.py`
2. **Input Constraints**: 
   - Enter the number of constraints
   - Input each constraint in format: `ax1 + bx2 <= c`
   - Confirm each constraint individually
3. **Objective Function**: Enter the objective function in format: `ax1 + bx2`
4. **View Results**: 
   - Graphical plot shows constraint lines and feasible region
   - Solution panel displays optimal values and coordinates

### Example Input

**Constraints:**
- `x1 + 3x2 <= 42`
- `x1 + 2x2 <= 40`
- `0.5x1 + x2 <= 15`

**Objective Function:**
- `22x1 + 45x2`

## 🏗️ Project Structure

```
linear-programming-visualizer/
├── App/
│   ├── Controller.py      # Business logic and data management
│   ├── graphicMethod.py   # Plotting and simplex algorithm
│   └── view.py           # GUI interface and user interactions
├── main.py               # Application entry point
├── requirements.txt      # Project dependencies
└── README.md            # Project documentation
```

## 🔧 Technical Details

### Architecture

The application follows the **MVC (Model-View-Controller)** pattern:

- **View** (`view.py`): PySide6 GUI components and user interface
- **Controller** (`Controller.py`): Input validation, data processing, and business logic
- **Model** (`graphicMethod.py`): Mathematical computations, plotting, and simplex algorithm

### Key Classes

- `MainWindow`: Main GUI application window
- `Controller`: Manages data flow and validation
- `GraphicMethod`: Handles mathematical operations and visualization

### Algorithms

- **Graphical Method**: Visualizes constraints and feasible regions
- **Simplex Algorithm**: Finds optimal solutions using scipy.optimize.linprog
- **Constraint Parsing**: Regular expressions for input validation

## 🎓 Educational Use

This tool is designed for:

- **Students** learning linear programming concepts
- **Educators** teaching optimization methods
- **Professionals** needing quick LP problem visualization
- **Researchers** prototyping optimization problems

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Known Issues

- Currently supports only 2-variable linear programming problems
- Requires constraints in standard form (<=, >=, =)
- Limited to maximization problems (minimization can be converted)

## 🔮 Future Enhancements

- [ ] Support for minimization problems
- [ ] Multi-variable problems (>2 variables)
- [ ] Export results to PDF/CSV
- [ ] Sensitivity analysis
- [ ] Multiple language support
- [ ] Dark theme option

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/linear-programming-visualizer/issues) page
2. Create a new issue with detailed description
3. Include screenshots and error messages if applicable

## 🙏 Acknowledgments

- Built with [PySide6](https://doc.qt.io/qtforpython/) for the GUI framework
- Uses [matplotlib](https://matplotlib.org/) for plotting capabilities
- Powered by [SciPy](https://scipy.org/) for optimization algorithms
- Inspired by educational needs in operations research

---

**Made with ❤️ for the optimization community**
