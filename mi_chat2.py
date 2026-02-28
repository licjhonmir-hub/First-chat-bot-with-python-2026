import tkinter as tk
#from tkinter import messagebox
from google import genai # ¡La nueva librería oficial!

# ==========================================
# 1. EL DESPERTAR DEL CEREBRO (Gemini 2.0)
# ==========================================
# Aquí inicializamos a nuestro asistente
try:
    # 1. Autenticación con nuestra llave
    cliente = genai.Client(api_key="")
    
    # 2. ¡EL SECRETO DE LA MEMORIA! 
    # En lugar de pedir una respuesta suelta, creamos una "Sesión de Chat"
    # Todo lo que pase dentro de 'sesion_chat' será recordado por la IA.
    sesion_chat = cliente.chats.create(model="gemini-2.0-flash")
    
except Exception as e:
    print(f"Error crítico al conectar con la IA: {e}")

# ==========================================
# 2. LA LÓGICA DE CONVERSACIÓN
# ==========================================
def enviar_mensaje(event=None):
    # ¿Qué escribió el usuario?
    mensaje_usuario = entrada_texto.get().strip()
    
    if mensaje_usuario == "":
        return # Si envió vacío, ignoramos

    # 1. Reflejar nuestro mensaje en la pantalla
    caja_chat.insert(tk.END, f"👤 Tú: {mensaje_usuario}\n")
    entrada_texto.delete(0, tk.END) # Limpiamos la cajita
    ventana.update() # Forzamos a la ventana a redibujarse al instante

    # 2. Hablar con Gemini
    try:
        # Ponemos un indicador visual de que la IA está pensando
        caja_chat.insert(tk.END, "🧠 Gemini está pensando...\n")
        ventana.update()
        
        # Le enviamos el mensaje a nuestra SESIÓN CON MEMORIA
        respuesta = sesion_chat.send_message(mensaje_usuario)
        
        # Borramos el texto de "Gemini está pensando..." (las últimas 2 líneas)
        caja_chat.delete("end-2l", tk.END) 
        
        # Imprimimos la brillante respuesta de la IA
        caja_chat.insert(tk.END, f"\n🤖 Gemini: {respuesta.text}\n\n")
        
    except Exception as e:
        caja_chat.insert(tk.END, f"\n❌ Uy, algo falló: {e}\n\n")

    # Mover el scroll hasta abajo automáticamente
    caja_chat.see(tk.END)

# ==========================================
# 3. CONSTRUYENDO LA INTERFAZ VISUAL
# ==========================================
ventana = tk.Tk()
ventana.title("Mi Asistente Virtual 2.0")
ventana.geometry("550x650")
ventana.config(bg="#2b2b2b") # Un elegante modo oscuro

# El historial del chat
caja_chat = tk.Text(ventana, bg="#1e1e1e", fg="white",
                     font=("Helvetica", 11), wrap=tk.WORD, padx=15, pady=15)
caja_chat.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

# Agrupamos la barra de abajo
marco_inferior = tk.Frame(ventana, bg="#2b2b2b")
marco_inferior.pack(fill=tk.X, padx=10, pady=10)

# La entrada de texto
entrada_texto = tk.Entry(marco_inferior, font=("Helvetica", 12),
                          bg="#3c3c3c", fg="white", insertbackground="white")
entrada_texto.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 10), ipady=8)

# El botón de enviar
boton_enviar = tk.Button(marco_inferior, text="Enviar", 
                         bg="#4CAF50", fg="white", 
                         font=("Helvetica", 10, "bold"), 
                         command=enviar_mensaje)
boton_enviar.pack(side=tk.RIGHT, ipadx=15, ipady=6)

# Truco de experiencia de usuario: Poder enviar presionando la tecla Enter
ventana.bind('<Return>', enviar_mensaje)

ventana.mainloop()