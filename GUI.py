import customtkinter as ctk
import time
class CGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Calculator')
        self.geometry('400x560')
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=0)
        self.columnconfigure(0, weight=2)
        display = ctk.CTkFrame(self, width=400, height=100)
        display.rowconfigure(0, weight=2)
        display.rowconfigure(0, weight=1)
        display.configure(fg_color = "#616161")
        display.grid(row = 0, column = 0, sticky = 'news')
        self.tracker = ctk.CTkLabel(display, text='', height= 40)
        self.tracker.grid(row = 0, column=0, padx= 5, pady= 10)
        self.cursor = ctk.CTkLabel(display, text='', height= 100)
        self.cursor.grid(row = 1, column=0, padx= 5, pady= 10)
        numpad = ctk.CTkFrame(self, width=400, height=600)
        numpad.configure(fg_color = "#2B2B2B")
        numpad.grid(row = 1, column = 0, sticky= 'nsew')
        for _ in range(4):
            numpad.rowconfigure(_, weight=4)
            numpad.columnconfigure(_, weight=7)
        button = ctk.CTkButton(numpad)
        # button.configure(fg_color='#FF0000')
        # button.grid(row=0, column=0)
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', 'x',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]
        for i, btn in enumerate(buttons):
            num = ctk.CTkButton(numpad, text=btn, fg_color="#4D4D4D", height=85, width= 102, hover_color= "#b8b8b8", font=('Arial', 32), command= lambda b=btn: self.press(b))
            num.grid(row = i // 4, column = i % 4, padx= 5, pady=5, sticky = 'nsew')
            
    def press(self, value):
        self.current = self.cursor.cget('text')
        if value == '+':
            if self.current:
                print(self.current)
            else:
                # self.var1 = float(self.cursor.cget('text'))
                print('yes')
                self.cursor.configure(text = '')
                self.operation = '+'
        elif value == '-':
            self.var1 = float(self.cursor.cget('text'))
            self.cursor.configure(text='')
            self.operation = '-'
        elif value == 'x':
            self.var1 = float(self.cursor.cget('text'))
            self.cursor.configure(text='')
            self.operation = 'x'
        elif value == '/':
            self.var1 = float(self.cursor.cget('text'))
            self.cursor.configure(text ='')
            self.operation = '/'
        elif value == '=':
            self.var2 = float(self.cursor.cget('text'))
            result = self.calcul(self.operation, self.var1, self.var2)
            self.cursor.configure(text = result)
        else:
            self.cursor.configure(text= self.current + value , font=('Arial', 46))
            # self.tracker.configure(text= current + value , font=('Arial', 16))
        
    def calcul(self, operation, v1, v2):
        if operation == '+':
            result = v1 + v2
        elif operation == '-':
            result = v1- v2
        elif operation == 'x':
            result = v1*v2
        elif operation == '/':
            if v2 == 0:
                result = 'ERR: DVS on 0 '
            else:
                result = v1/v2

        return result



calculator = CGUI()

calculator.mainloop()