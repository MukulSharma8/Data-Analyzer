import tkinter as tk
from tkinter import ttk
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import numpy as np
import matplotlib.pyplot as plt
from statistics import mode, StatisticsError


class DataAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 User Data Analyzer")
        self.root.geometry("600x420")

        # Apply bootstrap theme
        self.style = tb.Style("flatly")

        # Title
        ttk.Label(root, text="📈 User Data Analyzer", font=("Helvetica", 18, "bold")).pack(pady=15)

        # Input section
        ttk.Label(root, text="Enter numbers separated by commas (e.g. 10, 20, 30):").pack(pady=5)
        self.entry = ttk.Entry(root, width=55)
        self.entry.pack(pady=5)

        # Buttons frame
        btn_frame = ttk.Frame(root)
        btn_frame.pack(pady=15)

        ttk.Button(btn_frame, text="Mean", bootstyle=SUCCESS, command=self.calculate_mean).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Median", bootstyle=INFO, command=self.calculate_median).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Mode", bootstyle=WARNING, command=self.calculate_mode).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Plot Graph", bootstyle=PRIMARY, command=self.plot_data).grid(row=0, column=3, padx=5)

        # Output label
        self.output_label = ttk.Label(root, text="", font=("Courier", 13))
        self.output_label.pack(pady=20)

    def get_data(self):
        """Convert user input string to numeric list"""
        try:
            data = [float(x.strip()) for x in self.entry.get().split(",") if x.strip() != ""]
            if not data:
                raise ValueError("Empty input")
            return np.array(data)
        except ValueError:
            self.output_label.config(text="⚠️ Please enter valid numbers separated by commas.")
            return None

    def calculate_mean(self):
        data = self.get_data()
        if data is None:
            return
        mean_value = np.mean(data)
        self.output_label.config(text=f"Mean = {mean_value:.2f}")

    def calculate_median(self):
        data = self.get_data()
        if data is None:
            return
        median_value = np.median(data)
        self.output_label.config(text=f"Median = {median_value:.2f}")

    def calculate_mode(self):
        data = self.get_data()
        if data is None:
            return
        try:
            mode_value = mode(data)
            self.output_label.config(text=f"Mode = {mode_value}")
        except StatisticsError:
            self.output_label.config(text="No unique mode found (all values equally common).")

    def plot_data(self):
        data = self.get_data()
        if data is None:
            return
        plt.figure(figsize=(8, 4))
        plt.plot(data, marker='o', color='teal')
        plt.title("User Data Visualization")
        plt.xlabel("Index")
        plt.ylabel("Value")
        plt.grid(True)
        plt.show()


if __name__ == "__main__":
    root = tb.Window(themename="flatly")
    app = DataAnalyzerApp(root)
    root.mainloop()
