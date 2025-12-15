import tkinter as tk

# --- Nuevo alfabeto extendido (Letras, números y símbolos) ---
ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789!¡?¿@#$%&/()=.,;:-_+*<>[]{}^~"

def cifrar_vigenere(mensaje, clave):
    mensaje = mensaje.upper()
    clave = clave.upper()
    texto_cifrado = ""
    i = 0

    for letra in mensaje:
        if letra in ALFABETO:
            pos_m = ALFABETO.index(letra)
            pos_c = ALFABETO.index(clave[i % len(clave)])
            nueva_pos = (pos_m + pos_c) % len(ALFABETO)
            texto_cifrado += ALFABETO[nueva_pos]
            i += 1
        else:
            # Si es un emoji u otro caracter raro → no se cifra
            texto_cifrado += letra
    return texto_cifrado


def descifrar_vigenere(texto_cifrado, clave):
    texto_cifrado = texto_cifrado.upper()
    clave = clave.upper()
    texto_descifrado = ""
    i = 0

    for letra in texto_cifrado:
        if letra in ALFABETO:
            pos_cif = ALFABETO.index(letra)
            pos_c = ALFABETO.index(clave[i % len(clave)])
            nueva_pos = (pos_cif - pos_c) % len(ALFABETO)
            texto_descifrado += ALFABETO[nueva_pos]
            i += 1
        else:
            texto_descifrado += letra
    return texto_descifrado


# =========================
# ==== INTERFAZ TKINTER ===
# =========================

def boton_cifrar():
    mensaje = entrada_texto.get()
    clave = entrada_clave.get()

    if clave == "":
        area_resultado.delete("1.0", tk.END)
        area_resultado.insert(tk.END, "⚠️ ERROR: la clave no puede estar vacía.")
        return

    resultado = cifrar_vigenere(mensaje, clave)
    area_resultado.delete("1.0", tk.END)
    area_resultado.insert(tk.END, resultado)


def boton_descifrar():
    mensaje = entrada_texto.get()
    clave = entrada_clave.get()

    if clave == "":
        area_resultado.delete("1.0", tk.END)
        area_resultado.insert(tk.END, "⚠️ ERROR: la clave no puede estar vacía.")
        return

    resultado = descifrar_vigenere(mensaje, clave)
    area_resultado.delete("1.0", tk.END)
    area_resultado.insert(tk.END, resultado)


# Ventana principal
ventana = tk.Tk()
ventana.title("Cifrado de Vigenère (GUI)")
ventana.geometry("430x450")

tk.Label(ventana, text="Texto:", font=("Arial", 12)).pack(pady=5)
entrada_texto = tk.Entry(ventana, width=45)
entrada_texto.pack()

tk.Label(ventana, text="Clave:", font=("Arial", 12)).pack(pady=5)
entrada_clave = tk.Entry(ventana, width=45)
entrada_clave.pack(pady=3)

tk.Button(ventana, text="Cifrar", width=15, command=boton_cifrar).pack(pady=10)
tk.Button(ventana, text="Descifrar", width=15, command=boton_descifrar).pack()

tk.Label(ventana, text="Resultado:", font=("Arial", 12)).pack(pady=10)
area_resultado = tk.Text(ventana, height=6, width=50, font=("Arial", 11))
area_resultado.pack()

ventana.mainloop()
