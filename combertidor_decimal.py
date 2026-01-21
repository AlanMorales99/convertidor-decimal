from tkinter import*
from tkinter import ttk
from tkinter.messagebox import*

master= Tk()

var_numero= IntVar()
var_binario=IntVar()
var_octal=IntVar()
var_hexa=StringVar() # uso "StringVar" porque los caracteres incluyen letras
###################################################
#   MODELO  
###################################################

def entero_a_binario(entero): 
    binario = ""
    if entero == 0 or entero<-1: #caso especial
        var_binario.set(0)
        return "0"
    else:
        while (entero > 0):
            primer_resto = entero %2      
            binario = str(primer_resto) + binario 
            entero = entero// 2           
    
    var_binario.set(int(binario))


def entero_a_octa(entero):
    octal = ""
    if entero == 0 or entero<-1: #caso especial
        var_octal.set(0)
        return "0"
    else:
        while (entero > 0): 
            primer_resto = entero % 8      
            octal = str(primer_resto) + octal 
            entero = entero // 8           
    
    var_octal.set(int(octal))


def entero_a_hexadecimal(entero):
    hexadecimal = ""
    caracteres = "0123456789ABCDEF" #lista de caracteres
    if entero == 0:
       var_hexa.set("0") 
       return "0"
    while (entero > 0):
        resto = entero % 16         
        hexadecimal = caracteres[resto] + hexadecimal
        entero = entero // 16          
        
    var_hexa.set(hexadecimal)   


def conversion_final(numero):
   
    entero_a_binario(numero)
    entero_a_octa(numero)
    entero_a_hexadecimal(numero)   


###################################################
#   VISTA 
###################################################

def agregar_resultado():
    try:
        conversion_final(var_numero.get())
        tree.insert("","end", text=str(var_numero.get()), values=(var_binario.get(),var_octal.get(),var_hexa.get()))
    except:
        showerror("Error de entrada", "Solo se permiten números enteros.")


numero = Label(master, text="ingrese un numero",bg="#9bc1bc" )
numero.grid(row=0, column=0, sticky=W, padx=15)

entri_numero= Entry(master, textvariable=var_numero, width=35, bg="#f4f1bb" )
entri_numero.grid(row=0, column=1, sticky= W+E, padx=15)

resultado = Label(master, text="RESULTADO" )
resultado.grid(row=4, column=1, padx=15)


tree= ttk.Treeview(master)
tree["columns"]=("bin", "octa","hexa")
tree.column("#0",   width=100, minwidth=100, anchor=W)
tree.column("bin", width=100, minwidth=100, anchor=W)
tree.column("octa", width=100, minwidth=100, anchor=W)
tree.column("hexa", width=100, minwidth=100, anchor=W)
tree.grid(row=5, column=1, padx=20)


master.config(bg="#9bc1bc")
#encabezado
tree.heading("#0", text="Decimal")
tree.heading("bin", text="Binario")
tree.heading("octa", text="Octal")
tree.heading("hexa", text="Hexadecimal")

###################################################
#   controlador 
###################################################
boton_entero= Button(master, text="Convertir",anchor=CENTER, command=agregar_resultado)
boton_entero.grid(row=1, column=1, sticky=W+E,pady=20)

master.mainloop()