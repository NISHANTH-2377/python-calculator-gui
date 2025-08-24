from tkinter import Tk, Label, Button, StringVar, Entry

class CalculatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Simple Calculator")

        self.result_var = StringVar()
        self.create_widgets()

    def create_widgets(self):
        self.result_entry = Entry(self.master, textvariable=self.result_var, width=16, font=('Arial', 24), bd=10, insertwidth=2, bg="powder blue", justify='right')
        self.result_entry.grid(row=0, column=0, columnspan=4)

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        for (text, row, col) in buttons:
            self.create_button(text, row, col)

    def create_button(self, text, row, col):
        button = Button(self.master, text=text, padx=20, pady=20, font=('Arial', 18), command=lambda: self.on_button_click(text))
        button.grid(row=row, column=col)

    def on_button_click(self, char):
        if char == 'C':
            self.result_var.set('')
        elif char == '=':
            try:
                result = eval(self.result_var.get())
                self.result_var.set(result)
            except Exception as e:
                self.result_var.set('Error')
        else:
            current_text = self.result_var.get()
            self.result_var.set(current_text + char)