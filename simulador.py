# ===============================
# SIMULADOR DE LOGIN
# ===============================

usuario_correcto = "admin"
password_correcto = "1234"

intentos = 3

while intentos > 0:  # bucle para permitir varios intentos

    # Pedimos datos
    usuario = input("Ingrese su usuario: ")
    password = input("Ingrese su contraseña: ")

    # Guardamos versión original (para mostrar)
    usuario_mostrar = usuario

    # Normalizamos para comparar (evita errores de mayúsculas)
    usuario = usuario.lower()

    # VALIDACIÓN
    if usuario == usuario_correcto and password == password_correcto:
        
        # Mensaje de bienvenida (usa el original)
        print(f"✅ ¡Bienvenido, {usuario_mostrar}!")
        break

    else:
        intentos -= 1  # restamos intento
        print(f"❌ Usuario o contraseña incorrectos. Intentos restantes: {intentos}")

# Si se queda sin intentos
if intentos == 0:
    print("🚫 Has agotado tus intentos. Inténtalo más tarde.")