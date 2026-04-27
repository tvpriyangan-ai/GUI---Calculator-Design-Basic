# -*- coding: utf-8 -*-
"""
Created on Wed Apr 22 16:57:27 2026

@author: Priyangan
"""

import tkinter

class BMI_GUI:
    def __init__(self):
#create main window
        self.mw = tkinter.Tk()
        
        
        self.weight_label =tkinter.Label(self.mw, text = "Weight")
        self.weight_entry =tkinter.Entry(self.mw, width=25)
       
        self.height_label =tkinter.Label(self.mw, text = "Height")
        self.height_entry =tkinter.Entry(self.mw, width=25)
       
        self.BMI_val=tkinter.StringVar()
        
        self.BMI_label=tkinter.Label(self.mw,textvariable=self.BMI_val)
        self.BMI_button=tkinter.Button(self.mw,text="Calculator BMI", command=self.BMI_calc)        
        
        
        
        self.weight_label.grid(row=0, column=0)
        self.weight_entry.grid(row=0, column=1)
        self.height_label.grid(row=1, column=0)
        self.height_entry.grid(row=1, column=1)
        self.BMI_label.grid(row=2, column=1)
        self.BMI_button.grid(row=3, column=3)
        
        
        self.mw.configure(background="darkblue")
        self.BMI_button.configure(background="white")
        
        tkinter.mainloop()
        
        
       
        
    def BMI_calc(self):
        weight=float(self.weight_entry)
        height=float(self.height_entry)
        BMI=weight/(height*height)
       
        self.BMI_val.set(BMI)
    
gui= BMI_GUI()