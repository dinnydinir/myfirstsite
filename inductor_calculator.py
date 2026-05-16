#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Программа для расчёта параметров катушки индуктивности
с графическим интерфейсом на tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math


class InductorCalculator:
    """Класс калькулятора катушки индуктивности"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Расчёт катушки индуктивности")
        self.root.geometry("500x600")
        self.root.resizable(True, True)
        
        # Создание основного фрейма
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Настройка растягивания
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        self.create_widgets(main_frame)
    
    def create_widgets(self, parent):
        """Создание элементов интерфейса"""
        
        # Заголовок
        title_label = ttk.Label(parent, text="Калькулятор катушки индуктивности", 
                                font=('Arial', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Разделитель
        ttk.Separator(parent, orient='horizontal').grid(row=1, column=0, columnspan=2, sticky='ew', pady=10)
        
        row = 2
        
        # Тип расчёта
        ttk.Label(parent, text="Тип расчёта:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.calc_type = tk.StringVar(value="inductance")
        calc_frame = ttk.Frame(parent)
        calc_frame.grid(row=row, column=1, sticky=tk.W)
        ttk.Radiobutton(calc_frame, text="Найти индуктивность", variable=self.calc_type, 
                       value="inductance", command=self.toggle_inputs).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(calc_frame, text="Найти число витков", variable=self.calc_type, 
                       value="turns", command=self.toggle_inputs).pack(side=tk.LEFT, padx=5)
        
        row += 1
        
        # Форма катушки
        ttk.Label(parent, text="Форма катушки:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.coil_shape = tk.StringVar(value="single_layer")
        shape_frame = ttk.Frame(parent)
        shape_frame.grid(row=row, column=1, sticky=tk.W)
        ttk.Radiobutton(shape_frame, text="Однослойная", variable=self.coil_shape, 
                       value="single_layer", command=self.toggle_inputs).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(shape_frame, text="Многослойная", variable=self.coil_shape, 
                       value="multi_layer", command=self.toggle_inputs).pack(side=tk.LEFT, padx=5)
        
        row += 1
        
        # Диаметр катушки
        ttk.Label(parent, text="Диаметр катушки D (мм):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.diameter = ttk.Entry(parent, width=20)
        self.diameter.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.diameter.insert(0, "10")
        
        row += 1
        
        # Длина намотки
        ttk.Label(parent, text="Длина намотки l (мм):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.length = ttk.Entry(parent, width=20)
        self.length.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.length.insert(0, "20")
        
        row += 1
        
        # Число витков
        ttk.Label(parent, text="Число витков N:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.turns = ttk.Entry(parent, width=20)
        self.turns.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.turns.insert(0, "50")
        
        row += 1
        
        # Диаметр провода (для многослойной)
        ttk.Label(parent, text="Диаметр провода d (мм):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.wire_diameter = ttk.Entry(parent, width=20)
        self.wire_diameter.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.wire_diameter.insert(0, "0.5")
        
        row += 1
        
        # Толщина намотки (для многослойной)
        ttk.Label(parent, text="Толщина намотки t (мм):").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.thickness = ttk.Entry(parent, width=20)
        self.thickness.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.thickness.insert(0, "5")
        
        row += 1
        
        # Сердечник
        ttk.Label(parent, text="Относительная магнитная проницаемость μᵣ:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.permeability = ttk.Entry(parent, width=20)
        self.permeability.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.permeability.insert(0, "1")
        
        row += 1
        
        # Разделитель
        ttk.Separator(parent, orient='horizontal').grid(row=row, column=0, columnspan=2, sticky='ew', pady=20)
        
        row += 1
        
        # Кнопки
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=row, column=0, columnspan=2, pady=10)
        
        calc_button = ttk.Button(button_frame, text="Рассчитать", command=self.calculate)
        calc_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = ttk.Button(button_frame, text="Очистить", command=self.clear)
        clear_button.pack(side=tk.LEFT, padx=5)
        
        row += 1
        
        # Результат
        ttk.Label(parent, text="Результат:", font=('Arial', 12, 'bold')).grid(row=row, column=0, columnspan=2, pady=(20, 10))
        
        self.result_text = tk.Text(parent, height=8, width=50, font=('Courier', 10))
        self.result_text.grid(row=row+1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        parent.rowconfigure(row+1, weight=1)
        
        # Настройка видимости полей
        self.toggle_inputs()
    
    def toggle_inputs(self):
        """Управление видимостью полей ввода в зависимости от типа расчёта"""
        calc_type = self.calc_type.get()
        coil_shape = self.coil_shape.get()
        
        if calc_type == "inductance":
            self.turns.config(state='normal')
            self.length.config(state='normal')
        else:  # turns
            self.turns.config(state='disabled')
        
        if coil_shape == "multi_layer":
            self.wire_diameter.config(state='normal')
            self.thickness.config(state='normal')
        else:
            self.wire_diameter.config(state='disabled')
            self.thickness.config(state='disabled')
    
    def calculate_single_layer(self, D_mm, l_mm, N, mu_r):
        """Расчёт индуктивности однослойной катушки (формула Wheeler)"""
        D_cm = D_mm / 10  # перевод в см
        l_cm = l_mm / 10  # перевод в см
        
        if l_cm == 0:
            return None
        
        # Формула Wheeler для однослойной катушки (L в мкГн, размеры в см)
        L_uH = (D_cm * D_cm * N * N) / (9 * D_cm + 10 * l_cm)
        L_uH *= mu_r  # учёт сердечника
        
        return L_uH
    
    def calculate_multi_layer(self, D_mm, l_mm, N, t_mm, mu_r):
        """Расчёт индуктивности многослойной катушки"""
        D_cm = D_mm / 10
        l_cm = l_mm / 10
        t_cm = t_mm / 10
        
        if l_cm == 0 or t_cm == 0:
            return None
        
        # Формула для многослойной катушки
        L_uH = (0.8 * D_cm * D_cm * N * N) / (6 * D_cm + 9 * l_cm + 10 * t_cm)
        L_uH *= mu_r
        
        return L_uH
    
    def calculate_turns_single_layer(self, D_mm, l_mm, L_uH, mu_r):
        """Расчёт числа витков для однослойной катушки"""
        D_cm = D_mm / 10
        l_cm = l_mm / 10
        
        if l_cm == 0:
            return None
        
        # Из формулы Wheeler: N = sqrt(L * (9D + 10l) / D²)
        N = math.sqrt((L_uH * (9 * D_cm + 10 * l_cm)) / (D_cm * D_cm * mu_r))
        
        return N
    
    def calculate_turns_multi_layer(self, D_mm, l_mm, t_mm, L_uH, mu_r):
        """Расчёт числа витков для многослойной катушки"""
        D_cm = D_mm / 10
        l_cm = l_mm / 10
        t_cm = t_mm / 10
        
        if (6 * D_cm + 9 * l_cm + 10 * t_cm) == 0:
            return None
        
        # Из формулы для многослойной катушки
        denominator = 0.8 * D_cm * D_cm * mu_r
        numerator = L_uH * (6 * D_cm + 9 * l_cm + 10 * t_cm)
        N = math.sqrt(numerator / denominator)
        
        return N
    
    def calculate(self):
        """Выполнение расчёта"""
        try:
            # Получение значений
            D_mm = float(self.diameter.get().replace(',', '.'))
            l_mm = float(self.length.get().replace(',', '.'))
            N_input = self.turns.get().strip()
            mu_r = float(self.permeability.get().replace(',', '.'))
            
            coil_shape = self.coil_shape.get()
            calc_type = self.calc_type.get()
            
            if N_input and N_input not in ['', '-']:
                N = float(N_input.replace(',', '.'))
            else:
                N = None
            
            # Проверка входных данных
            if D_mm <= 0 or l_mm <= 0:
                messagebox.showerror("Ошибка", "Диаметр и длина должны быть положительными числами!")
                return
            
            if mu_r <= 0:
                messagebox.showerror("Ошибка", "Магнитная проницаемость должна быть положительной!")
                return
            
            result_lines = []
            result_lines.append("=" * 45)
            result_lines.append("РЕЗУЛЬТАТЫ РАСЧЁТА")
            result_lines.append("=" * 45)
            result_lines.append(f"Форма катушки: {'Однослойная' if coil_shape == 'single_layer' else 'Многослойная'}")
            result_lines.append(f"Диаметр катушки D: {D_mm} мм")
            result_lines.append(f"Длина намотки l: {l_mm} мм")
            result_lines.append(f"Магнитная проницаемость μᵣ: {mu_r}")
            result_lines.append("-" * 45)
            
            if calc_type == "inductance":
                # Расчёт индуктивности
                if N is None or N <= 0:
                    messagebox.showerror("Ошибка", "Введите корректное число витков!")
                    return
                
                result_lines.append(f"Число витков N: {int(N)}")
                
                if coil_shape == "single_layer":
                    L_uH = self.calculate_single_layer(D_mm, l_mm, N, mu_r)
                else:
                    t_mm = float(self.thickness.get().replace(',', '.'))
                    if t_mm <= 0:
                        messagebox.showerror("Ошибка", "Толщина намотки должна быть положительной!")
                        return
                    result_lines.append(f"Толщина намотки t: {t_mm} мм")
                    L_uH = self.calculate_multi_layer(D_mm, l_mm, N, t_mm, mu_r)
                
                if L_uH is not None:
                    result_lines.append("")
                    result_lines.append(f"Индуктивность L = {L_uH:.3f} мкГн")
                    result_lines.append(f"                 = {L_uH/1000:.6f} мГн")
                    result_lines.append(f"                 = {L_uH*1000:.3f} нГн")
                    
                    # Дополнительная информация
                    if coil_shape == "single_layer":
                        pitch = l_mm / N if N > 0 else 0
                        result_lines.append("")
                        result_lines.append(f"Шаг намотки: {pitch:.3f} мм/виток")
                else:
                    messagebox.showerror("Ошибка", "Невозможно выполнить расчёт!")
                    return
                    
            else:  # calc_type == "turns"
                # Расчёт числа витков
                try:
                    L_target = float(self.turns.get().replace(',', '.'))
                except:
                    # Если в поле turns пусто, запрашиваем индуктивность
                    dialog = tk.Toplevel(self.root)
                    dialog.title("Введите индуктивность")
                    dialog.geometry("300x150")
                    dialog.transient(self.root)
                    dialog.grab_set()
                    
                    ttk.Label(dialog, text="Целевая индуктивность (мкГн):").pack(pady=10)
                    L_entry = ttk.Entry(dialog, width=20)
                    L_entry.pack(pady=5)
                    L_entry.focus()
                    
                    def on_ok():
                        nonlocal L_target
                        try:
                            L_target = float(L_entry.get().replace(',', '.'))
                            dialog.destroy()
                            self.calculate_turns_result(D_mm, l_mm, coil_shape, mu_r, L_target, result_lines)
                        except ValueError:
                            messagebox.showerror("Ошибка", "Введите корректное число!", parent=dialog)
                    
                    ttk.Button(dialog, text="OK", command=on_ok).pack(pady=10)
                    dialog.wait_window()
                    return
                
                self.calculate_turns_result(D_mm, l_mm, coil_shape, mu_r, L_target, result_lines)
            
            # Вывод результата
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "\n".join(result_lines))
            
        except ValueError as e:
            messagebox.showerror("Ошибка", f"Проверьте правильность ввода данных!\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка при расчёте:\n{str(e)}")
    
    def calculate_turns_result(self, D_mm, l_mm, coil_shape, mu_r, L_target, result_lines):
        """Расчёт и вывод числа витков"""
        result_lines.append(f"Целевая индуктивность L: {L_target} мкГн")
        
        if coil_shape == "single_layer":
            N = self.calculate_turns_single_layer(D_mm, l_mm, L_target, mu_r)
        else:
            t_mm = float(self.thickness.get().replace(',', '.'))
            if t_mm <= 0:
                messagebox.showerror("Ошибка", "Толщина намотки должна быть положительной!")
                return
            result_lines.append(f"Толщина намотки t: {t_mm} мм")
            N = self.calculate_turns_multi_layer(D_mm, l_mm, t_mm, L_target, mu_r)
        
        if N is not None:
            result_lines.append("")
            result_lines.append(f"Необходимое число витков N ≈ {math.ceil(N)}")
            result_lines.append(f"(точное значение: {N:.2f})")
            
            if coil_shape == "single_layer":
                pitch = l_mm / math.ceil(N) if math.ceil(N) > 0 else 0
                result_lines.append(f"Шаг намотки: {pitch:.3f} мм/виток")
        else:
            messagebox.showerror("Ошибка", "Невозможно выполнить расчёт!")
    
    def clear(self):
        """Очистка всех полей"""
        self.diameter.delete(0, tk.END)
        self.diameter.insert(0, "10")
        self.length.delete(0, tk.END)
        self.length.insert(0, "20")
        self.turns.delete(0, tk.END)
        self.turns.insert(0, "50")
        self.wire_diameter.delete(0, tk.END)
        self.wire_diameter.insert(0, "0.5")
        self.thickness.delete(0, tk.END)
        self.thickness.insert(0, "5")
        self.permeability.delete(0, tk.END)
        self.permeability.insert(0, "1")
        self.result_text.delete(1.0, tk.END)
        self.toggle_inputs()


def main():
    """Точка входа в приложение"""
    root = tk.Tk()
    
    # Установка стиля
    style = ttk.Style()
    style.theme_use('clam')
    
    app = InductorCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
