import math as m
from PyQt5.QtWidgets import QApplication, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget, QMessageBox

# Constants
p0 = 101325  # Pa - sea level pressure
T0 = 288.2  # K - sea level temperature
R = 287.08  # J/kg/K - air
g = 9.80665  # m/s^2

# Atmospheric layers
def troposphere(p0, T0, h):
    lapse_rate = -0.00651  # K/m
    T = T0 + lapse_rate * h
    p = p0 * (T / T0) ** (g / (lapse_rate * R))
    rho = p / (R * T)
    return p, T, rho

def tropopause(p1, T1, h):
    T = T1
    p = p1 * m.exp(-g * (h - 11000) / (R * T1))
    rho = p / (R * T)
    return p, T, rho

def stratosphere(p2, T2, h):
    lapse_rate = 0.003  # K/m
    T = T2 + lapse_rate * (h - 25000)
    p = p2 * (T / T2) ** (-g / (lapse_rate * R))
    rho = p / (R * T)
    return p, T, rho

def stratopause(p3, T3, h):
    T = T3
    p = p3 * m.exp(-g * (h - 47000) / (R * T3))
    rho = p / (R * T)
    return p, T, rho

def mesosphere(p4, T4, h):
    lapse_rate = -0.0045  # K/m
    T = T4 + lapse_rate * (h - 53000)
    p = p4 * (T / T4) ** (g / (lapse_rate * R))
    rho = p / (R * T)
    return p, T, rho

# Main application class
class AltitudeCalculatorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Altitude Calculator")
        self.setGeometry(100, 100, 400, 200)

        # Layout
        layout = QVBoxLayout()

        # Input field
        self.label_input = QLabel("Enter Altitude (m):")
        layout.addWidget(self.label_input)

        self.input_altitude = QLineEdit()
        layout.addWidget(self.input_altitude)

        # Calculate button
        self.button_calculate = QPushButton("Calculate")
        self.button_calculate.clicked.connect(self.calculate)
        layout.addWidget(self.button_calculate)

        # Result label
        self.label_result = QLabel("")
        layout.addWidget(self.label_result)

        self.setLayout(layout)

    def calculate(self):
        try:
            h_1 = float(self.input_altitude.text())
            if h_1 <= 11000:
                p, T, rho = troposphere(p0, T0, h_1)
                layer = "Troposphere"
            elif h_1 <= 25000:
                p1, T1, _ = troposphere(p0, T0, 11000)
                p, T, rho = tropopause(p1, T1, h_1)
                layer = "Tropopause"
            elif h_1 <= 47000:
                p1, T1, _ = troposphere(p0, T0, 11000)
                p2, T2, _ = tropopause(p1, T1, 25000)
                p, T, rho = stratosphere(p2, T2, h_1)
                layer = "Stratosphere"
            elif h_1 <= 53000:
                p1, T1, _ = troposphere(p0, T0, 11000)
                p2, T2, _ = tropopause(p1, T1, 25000)
                p3, T3, _ = stratosphere(p2, T2, 47000)
                p, T, rho = stratopause(p3, T3, h_1)
                layer = "Stratopause"
            elif h_1 <= 80000:
                p1, T1, _ = troposphere(p0, T0, 11000)
                p2, T2, _ = tropopause(p1, T1, 25000)
                p3, T3, _ = stratosphere(p2, T2, 47000)
                p4, T4, _ = stratopause(p3, T3, 53000)
                p, T, rho = mesosphere(p4, T4, h_1)
                layer = "Mesosphere"
            else:
                QMessageBox.critical(self, "Error", "Altitude out of range for this model.")
                return

            # Display results
            self.label_result.setText(
                f"Layer: {layer}\nPressure: {p:.2f} Pa\nTemperature: {T:.2f} K\nDensity: {rho:.4f} kg/m³"
            )
        except ValueError:
            QMessageBox.critical(self, "Error", "Please enter a valid number for altitude.")

# Run the application
if __name__ == "__main__":
    app = QApplication([])
    window = AltitudeCalculatorApp()
    window.show()
    app.exec_()
