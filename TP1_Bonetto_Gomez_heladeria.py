import tkinter as tk
from tkinter import messagebox #importa ventanass como de error, alerta,etc.

ventana = tk.Tk()
ventana.title("Heladeria Dulce Frío.")
ventana.geometry("1024x900")

#================ DECORACION ===========================================================================
deco = tk.Frame(ventana, bg="#0B566D", width=1500, height=120)
deco.pack()
deco2 = tk.Frame(ventana, bg="#A4DBE2", width=1500, height=55)
deco2.place(x=0, y=20)
deco3 = tk.Frame(ventana, bg="#0B566D", width=800, height=85)
deco3.place(x=550, y=150)
titulo = tk.Label(ventana, text="Heladeria Dulce Frío", font=("Lucida Handwriting", 26), bg="#A4DBE2")
titulo.place(x=520, y=20)
eslogan = tk.Label(ventana, text="Donde el frío se vuelve dulce", font=("Segoe UI", 18), bg="#0B566D", fg="white")
eslogan.place(x=570, y=80)
motivacion = tk.Label(ventana, text="¡Realiza Tu Pedido!", font=("Segoe UI", 28), bg="#0B566D", fg="white")
motivacion.place(x=800, y=160)

#======================== Listas, Variables y Diccionarios ========================================================

cucurucho = None
lista = None

lista_sabores = [
    "Frutilla",
    "Limón",
    "Maracuyá",
    "Ananá",
    "Naranja",
    "Chocolate",
    "Vainilla",
    "Dulce de leche",
    "Menta granizada",
    "Banana split",
    "Crema americana",
    "Chocolate blanco",
    "Sambayón",
    "Frutos del bosque",
    "Durazno a la crema",
    "Granizado"
]

lista_promocion=["--------------PROMOS----------------",
                "1KG:....$3000",
                "1/2KG:....$2500",
                "3/4KG:....$2000",
                "1/4KG:....$1800",
                "-------------------------------------------",
                "1 bocha de helado:....$800",
                "2 bochas de helado:....$1200",
                "3 bochas de helado:....$1600",
                "-------------------------------------------",
                "Batido:....$1600",
                "Palito de agua o crema:....$700",
                ]

lista_productos={"1KG":{"precio":3000,"sabores":4},    
                  "1/2KG":{"precio":2500, "sabores":3}, 
                  "3/4KG":{"precio":2000, "sabores":3},
                  "1/4KG":{"precio":1800, "sabores":2},                  #che meli, aca creo que nos conviene usar diccionario. 
                  "Palito de agua o crema":{"precio":700, "sabores":1},  #asi es mas facil dsp buscar productos y calcular los precios.         
                  "1 bocha de helado":{"precio":800, "sabores":1},
                  "2 bochas de helado":{"precio":1200, "sabores":2},
                  "3 bochas de helado":{"precio":1600, "sabores":3},
                  "Batido":{"precio":1600, "sabores":1},
                 
}

pedido_cliente = []

#===========================FUNCIONES==================================================================

def mostrar_sabores():
    global lista
    
    if lista is not None and lista.winfo_exists(): #si ya se está mostrando la lista en la ventana, si volves a 
        lista.destroy()                            #presionar sobre el botón, la lista se "destruye" y luego al presionar el botón reinicia                          
        lista = None
        return
    
    lista = tk.Listbox(ventana, width=22, height=16, font=("Arial", 14), bg="white", exportselection=False, selectmode=tk.MULTIPLE) #crea la listbox de los sabores
                                                                                         #exportselection permite que seleccionemos elementos en la listbox, pero las mantiene seleccionadas si seleccionadas en la otra listbox por ejemplo.
    for sabor in lista_sabores:
        lista.insert(tk.END, sabor)  #va agregando los sabores de la lista a la listbox
    lista.place(x=1020, y=320) 
    

def pedir_sabores():   
    try:
           
        seleccion_sabor = lista.curselection() #obtiene la poscicion de los elementos seleccionados
        
        sabores=[]
        
        for i in seleccion_sabor:
            sabores.append(lista.get(i)) 
        return sabores
    
    except:
        return []
 
def mostrar_productos():
    global cucurucho
    
    if cucurucho is not None and cucurucho.winfo_exists():
        cucurucho.destroy()
        cucurucho = None
        return
    
    cucurucho = tk.Listbox(ventana, width=20, height=9, font=("Arial", 16), bg="white", exportselection=False)
    
    for prod in lista_productos:
        cucurucho.insert(tk.END, prod)
    cucurucho.place(x=660, y=320)   
    
def seleccionar_producto():
    try:
        seleccion_p = cucurucho.curselection()
        
        if not seleccion_p:
            return None
        
        producto = cucurucho.get(seleccion_p[0])
        
        return producto 
    except:
        return None 

def pedido():
    producto = seleccionar_producto()
    sabores = pedir_sabores()
    
    if producto is None:
        messagebox.showwarning("Atencion", "Por favor, elegi un producto") #abre una ventanita nueva y muestra el mensajee
        return

    if producto in lista_productos:
        datos = lista_productos[producto]
        precio = datos["precio"]
        max_sabores = datos["sabores"] 
        
        if max_sabores > 0 and len(sabores) == 0:
            messagebox.showwarning("Atención", "Por favor, elegí los sabores.")
            return

        if len(sabores) > max_sabores:
            messagebox.showerror("Error", f"Para {producto} el máximo es {max_sabores} sabores.")
            return
            
        resumen = f"PRODUCTO: {producto}\nSABORES: {', '.join(sabores)}\nTOTAL: ${precio}" 
        messagebox.showinfo("Ticket Dulce Frío", resumen)

def limpiar():

    pedido_cliente.clear() #borra la lista de pedidous
    
    try:
        cucurucho.selection_clear(0, tk.END)
    except:
        pass #ignora el error
    
    try:
        lista.selection_clear(0, tk.END)
    except:
        pass
    
    messagebox.showinfo("Pedido borrado", "Se limpiaron los productos seleccionados")
    
#==================DECO Y BOTONES=========================================================================

menu = tk.Frame(ventana, bg="#0B566D", width=450, height=695)
menu.place(x=100, y=150)

promos="\n".join(lista_promocion)
precio=tk.Label(menu, text=promos, font=("Arial",18), justify="left", bg="white", padx=10, pady=10)
precio.place(x=45, y=100)

menu_pedido = tk.Frame(ventana, bg="#B4D0D9", width=800, height=610)
menu_pedido.place(x=550, y=235)

boton1 = tk.Button(ventana, text="Productos", font=("Arial",22), command=mostrar_productos, bg="#DC9988")
boton1.place(x=710, y=250)

boton2 = tk.Button(ventana, text="Sabores disponibles", font=("Arial",22), command=mostrar_sabores, bg="#DC9988")
boton2.place(x=1000, y=250)

boton_confirmar=tk.Button(ventana, text="Confirmar Pedido", font=("Arial",18), command=pedido, bg="#90DA66")
boton_confirmar.place(x=680, y=570)

boton_limpiar = tk.Button(ventana, text="Limpiar pedido", font=("Arial",18), command=limpiar, bg="#F37D5F")
boton_limpiar.place(x=680, y=630)

ventana.mainloop() #mantiene la ventana abierta hasta cerrarla.

