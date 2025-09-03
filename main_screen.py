import tkinter as tk
import math
from cmath import phase
def run_main_app():
    root = tk.Tk()
    root.title(" Bitvolt Electrical Circuit Simulator")
    root.geometry("900x650")
    root.config(bg="#dff9fb")

    circuit_elements = []
    voltage_source = {"type": None, "value": 0, "frequency": 0}
    parallel_group = []

    def draw_voltage_source(canvas, x, y):
        radius = 30
        canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                          outline="#2c3e50", width=1, fill="#f1c40f")
        canvas.create_line(x + radius, y, x + radius + 40, y, width=1, fill="#2c3e50")
        canvas.create_line(x - radius, y, x - radius - 40, y, width=1, fill="#2c3e50")
        canvas.create_text(x, y, text=f"{voltage_source['value']}V\n{voltage_source['type']}",
                          font=("Arial", 12), fill="#2c3e50")

    def draw_element(canvas, x, y, value, elem_type):
        if elem_type == "R":
            elem_length = 30
            segments = 7
            for i in range(segments):
                x1 = x + (i * elem_length / segments)
                y_offset = -10 if i % 2 == 0 else 10
                canvas.create_line(x1, y + y_offset, x1 + (elem_length / segments), y - y_offset,
                                 width=1, fill="#e74c3c")
            canvas.create_text(x + elem_length / 2, y - 30, text=f"{value}Ω",
                             font=("Arial", 12), fill="#2c3e50")
            return x + elem_length
        elif elem_type == "L":
            canvas.create_line(x, y, x + 20, y, width=1)
            canvas.create_arc(x + 20, y - 10, x + 40, y + 10, start=0, extent=180, style='arc', width=1)
            canvas.create_arc(x + 40, y - 10, x + 60, y + 10, start=0, extent=180, style='arc', width=1)
            canvas.create_arc(x + 60, y - 10, x + 80, y + 10, start=0, extent=180, style='arc', width=1)
            canvas.create_line(x + 80, y, x + 100, y, width=1)
            canvas.create_text(x + 50, y - 25, text=f"{value}mH", font=("Arial", 12), fill="#2c3e50")
            return x + 100
        elif elem_type == "C":
            canvas.create_line(x, y, x + 30, y, width=1)
            canvas.create_line(x + 30, y - 20, x + 30, y + 20, width=1)
            canvas.create_line(x + 40, y - 20, x + 40, y + 20, width=1)
            canvas.create_line(x + 40, y, x + 70, y, width=1)
            canvas.create_text(x + 35, y - 25, text=f"{value}µF", font=("Arial", 12), fill="#2c3e50")
            return x + 70
        return x

    def draw_parallel_branch(canvas, x, y, branches):
        vertical_gap = 100
        branch_length = 120
        total_branches = len(branches)
        start_y = y - (total_branches - 1) * vertical_gap / 2

        canvas.create_line(x, start_y, x, start_y + vertical_gap * (total_branches - 1), width=1, fill="#2c3e50")
        canvas.create_line(x + branch_length, start_y, x + branch_length, start_y + vertical_gap * (total_branches - 1), width=1, fill="#2c3e50")

        for i, branch in enumerate(branches):
            branch_y = start_y + i * vertical_gap
            canvas.create_line(x, branch_y, x + branch_length, branch_y, width=1, fill="#2c3e50")
            elem_x = x + 10
            for val, typ in branch:
                elem_x = draw_element(canvas, elem_x, branch_y, val, typ) + 10

        return x + branch_length + 10

    def draw_circuit(canvas):
        canvas.delete("all")
        start_x, start_y = 150, 200
        x, y = start_x, start_y

        draw_voltage_source(canvas, x, y)
        x += 60

        for i, element in enumerate(circuit_elements):
            if i > 0:
                canvas.create_line(x, y, x + 10, y, width=1, fill="#2c3e50")
                x += 10

            if isinstance(element, list):
                x = draw_parallel_branch(canvas, x, y, element)
            else:
                val, typ = element
                x = draw_element(canvas, x, y, val, typ)

        close_path_y = y + 150
        canvas.create_line(x, y, x + 60, y, width=1, fill="#2c3e50")
        canvas.create_line(x + 60, y, x + 60, close_path_y, width=1, fill="#2c3e50")
        canvas.create_line(x + 60, close_path_y, start_x - 100, close_path_y, width=1, fill="#2c3e50")
        canvas.create_line(start_x - 100, close_path_y, start_x - 100, y, width=1, fill="#2c3e50")
        canvas.create_line(start_x - 100, y, start_x - 60, y, width=1, fill="#2c3e50")

    def add_voltage():
        try:
            voltage_value = voltage_entry.get().strip()
            frequency_value = frequency_entry.get().strip()

            if not (voltage_value and frequency_value):
                raise ValueError("Please fill all fields")

            voltage_source["value"] = float(voltage_value)
            voltage_source["frequency"] = float(frequency_value)
            voltage_source["type"] = source_type_var.get()

            if voltage_source["type"] not in ["DC", "AC"]:
                raise ValueError("Invalid source type")

            status_label.config(text="✓ Voltage source set successfully", fg="#27ae60")
            draw_circuit(canvas)
        except Exception as e:
            status_label.config(text=f"✗ Error: {str(e)}", fg="#e74c3c")

    def add_element():
        try:
            value = float(element_entry.get())
            element_type = element_type_var.get()
            connection_type = connection_var.get()

            if connection_type == "Series":
                if parallel_group:
                    circuit_elements.append(parallel_group.copy())
                    parallel_group.clear()
                circuit_elements.append((value, element_type))
            else:
                if not parallel_group:
                    parallel_group.append([])
                parallel_group[-1].append((value, element_type))

            status_label.config(text="✓ Element added", fg="#27ae60")
            draw_circuit(canvas)
        except:
            status_label.config(text="✗ Invalid value!", fg="#e74c3c")

    def new_parallel_branch():
        if parallel_group:
            parallel_group.append([])
            status_label.config(text="✓ New parallel branch started", fg="#2980b9")
        else:
            status_label.config(text="✗ Add one parallel element first", fg="#e74c3c")

    def finish_parallel():
        if parallel_group:
            circuit_elements.append(parallel_group.copy())
            parallel_group.clear()
            draw_circuit(canvas)
            status_label.config(text="✓ Parallel group added", fg="#27ae60")
        else:
            status_label.config(text="✗ No parallel group to add", fg="#e74c3c")

    def get_impedance(value, elem_type, frequency):
        if voltage_source["type"] == "DC":
            if elem_type == "R":
                return complex(value, 0)
            elif elem_type == "L":
                return complex(0, 0)
            elif elem_type == "C":
                return complex(float('inf'), 0)
        else:
            omega = 2 * math.pi * frequency
            if elem_type == "R":
                return complex(value, 0)
            elif elem_type == "L":
                return complex(0, omega * value)
            elif elem_type == "C":
                return complex(0, -1 / (omega * value)) if omega * value != 0 else complex(float('inf'), 0)
        return complex(0, 0)

    def calculate_impedance():
        try:
            if not voltage_source["type"]:
                raise ValueError("Please set voltage source first")

            voltage = voltage_source["value"]
            frequency = voltage_source["frequency"]

            if voltage <= 0:
                raise ValueError("Voltage must be positive")
            if voltage_source["type"] == "AC" and frequency <= 0:
                raise ValueError("Frequency must be positive for AC")

            total_z = complex(0, 0)

            for element in circuit_elements:
                if isinstance(element, list):
                    parallel_admittance = complex(0, 0)
                    for branch in element:
                        branch_z = complex(0, 0)
                        for val, typ in branch:
                            if typ == "C":
                                val = val * 1e-6
                            elif typ == "L":
                                val = val * 1e-3
                            branch_z += get_impedance(val, typ, frequency)
                        if branch_z != 0:
                            parallel_admittance += 1 / branch_z
                    if parallel_admittance != 0:
                        total_z += 1 / parallel_admittance
                else:
                    val, typ = element
                    if typ == "C":
                        val = val * 1e-6
                    elif typ == "L":
                        val = val * 1e-3
                    total_z += get_impedance(val, typ, frequency)

            real_part = total_z.real
            imag_part = total_z.imag
            magnitude = abs(total_z)
            phase_angle = math.degrees(phase(total_z))

            result_text = f"Total Impedance: {real_part:.2f} {'+' if imag_part >= 0 else '-'} j{abs(imag_part):.2f} Ω\n"
            result_text += f"Magnitude: {magnitude:.2f} Ω\n"
            result_text += f"Phase Angle: {phase_angle:.2f}°\n"

            if magnitude > 0:
                current = (voltage / magnitude) * 1000
                result_text += f"Total Current: {current:.2f} mA"
            else:
                result_text += "Total Current: ∞"

            show_result(result_text)

        except Exception as e:
            status_label.config(text=f"✗ Error: {str(e)}", fg="#e74c3c")

    def show_result(text):
        result_label.config(text=text, font=("Arial", 10, "bold"))

    frame = tk.Frame(root, bg="#dff9fb")
    frame.pack(pady=20)

    canvas = tk.Canvas(frame, width=1000, height=400, bg="#ecf0f1")
    canvas.grid(row=0, column=0, columnspan=4)

    tk.Label(frame, text="Voltage Value (V):", bg="#dff9fb").grid(row=1, column=0)
    voltage_entry = tk.Entry(frame)
    voltage_entry.grid(row=1, column=1)

    tk.Label(frame, text="Frequency (Hz):", bg="#dff9fb").grid(row=1, column=2)
    frequency_entry = tk.Entry(frame)
    frequency_entry.grid(row=1, column=3)

    tk.Label(frame, text="Source Type:", bg="#dff9fb").grid(row=2, column=0)
    source_type_var = tk.StringVar(value="DC")
    tk.OptionMenu(frame, source_type_var, "DC", "AC").grid(row=2, column=1)

    tk.Button(frame, text="Set Voltage Source",bg='#249794' ,command=add_voltage).grid(row=3, column=0, columnspan=4)

    tk.Label(frame, text="Element Value:", bg="#dff9fb").grid(row=4, column=0)
    element_entry = tk.Entry(frame)
    element_entry.grid(row=4, column=1)

    tk.Label(frame, text="Element Type:", bg="#dff9fb").grid(row=4, column=2)
    element_type_var = tk.StringVar(value="R")
    tk.OptionMenu(frame, element_type_var, "R", "L", "C").grid(row=4, column=3)

    tk.Label(frame, text="Connection Type:", bg="#dff9fb").grid(row=5, column=0)
    connection_var = tk.StringVar(value="Series")
    tk.OptionMenu(frame, connection_var, "Series", "Parallel").grid(row=5, column=1)


    tk.Button(frame, text="Add Element",bg='#249794' ,command=add_element).grid(row=6, column=0, columnspan=2)
    tk.Button(frame, text="New Parallel Branch",bg='#249794' ,command=new_parallel_branch).grid(row=6, column=2)
    tk.Button(frame, text="Finish Parallel",bg='#249794' ,command=finish_parallel).grid(row=6, column=3)

    status_label = tk.Label(root, text="", font=("Arial", 12), bg="#dff9fb")
    status_label.pack()

    result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#dff9fb")
    result_label.pack()

    tk.Button(root, text="Calculate Impedance",bg= '#249794',command=calculate_impedance).pack(pady=10)

    root.mainloop()


