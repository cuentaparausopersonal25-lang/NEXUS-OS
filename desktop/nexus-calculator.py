#!/usr/bin/env python3
"""NEXUS Calculator: small arithmetic calculator with a restricted AST evaluator."""
import ast, operator, tkinter as tk
from tkinter import messagebox

OPS={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.FloorDiv:operator.floordiv,ast.Mod:operator.mod,ast.Pow:operator.pow,ast.UAdd:operator.pos,ast.USub:operator.neg}
def calculate(expression):
    tree=ast.parse(expression,mode="eval")
    def visit(node):
        if isinstance(node,ast.Expression):return visit(node.body)
        if isinstance(node,ast.Constant) and type(node.value) in (int,float):return node.value
        if isinstance(node,ast.BinOp) and type(node.op) in OPS:
            left,right=visit(node.left),visit(node.right)
            if isinstance(node.op,ast.Pow) and abs(right)>10:raise ValueError("Exponente demasiado grande")
            value=OPS[type(node.op)](left,right)
            if abs(value)>1e100:raise ValueError("Resultado fuera de rango")
            return value
        if isinstance(node,ast.UnaryOp) and type(node.op) in OPS:return OPS[type(node.op)](visit(node.operand))
        raise ValueError("Solo se permiten operaciones aritméticas básicas")
    return visit(tree)
class Calculator:
    def __init__(self,root):
        self.root=root;root.title("NEXUS Calculator");root.geometry("390x460");root.configure(bg="#080e1d")
        self.expr=tk.StringVar()
        tk.Label(root,text="NEXUS CALCULATOR",bg="#080e1d",fg="#71d4ff",font=("Segoe UI",16,"bold")).pack(pady=18)
        entry=tk.Entry(root,textvariable=self.expr,justify="right",font=("Segoe UI",20),bg="#111c33",fg="#eff6ff",insertbackground="white",relief="flat")
        entry.pack(fill="x",padx=18,ipady=12);entry.focus_set()
        grid=tk.Frame(root,bg="#080e1d");grid.pack(fill="both",expand=True,padx=16,pady=16)
        keys=("7","8","9","÷","4","5","6","×","1","2","3","−","0",".","(",")","+","%","⌫","C","=")
        for i,key in enumerate(keys):
            b=tk.Button(grid,text=key,command=lambda k=key:self.press(k),bg="#1c3152" if key!="=" else "#2457a1",fg="white",relief="flat",font=("Segoe UI",13,"bold"))
            b.grid(row=i//4,column=i%4,sticky="nsew",padx=3,pady=3)
            grid.grid_columnconfigure(i%4,weight=1);grid.grid_rowconfigure(i//4,weight=1)
        entry.bind("<Return>",lambda _:self.press("="))
    def press(self,key):
        if key=="C":self.expr.set("")
        elif key=="⌫":self.expr.set(self.expr.get()[:-1])
        elif key=="=":
            try:self.expr.set(str(calculate(self.expr.get().replace("×","*").replace("÷","/").replace("−","-"))))
            except Exception as exc:messagebox.showerror("NEXUS Calculator",str(exc),parent=self.root)
        else:self.expr.set(self.expr.get()+({"×":"*","÷":"/","−":"-"} .get(key,key)))
if __name__=="__main__":
    root=tk.Tk();Calculator(root);root.mainloop()
