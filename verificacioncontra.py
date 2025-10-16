# --- Analizador de contraseñas con verificador de filtradas ---

# Lista de contraseñas comunes o filtradas
contraseñas_filtradas = [
    "123456", "password", "qwerty", "admin", "abc123", "111111",
    "123123", "12345678", "iloveyou", "000000", "hola1234", "password1"
]

password = input("Introduce la contraseña: ").strip()

# 1️⃣ Verificación básica
if len(password) < 8:
    print("❌ Débil: debe tener al menos 8 caracteres.")
else:
    tiene_digito = any(c.isdigit() for c in password)
    tiene_mayuscula = any(c.isupper() for c in password)
    tiene_minuscula = any(c.islower() for c in password)
    simbolos = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"
    tiene_simbolo = any(c in simbolos for c in password)

    # 2️⃣ Comprobación en lista de contraseñas filtradas
    if password.lower() in contraseñas_filtradas:
        print("🚨 Contraseña filtrada o muy común. ¡Cámbiala inmediatamente!")
    else:
        print("✅ No está en la lista de contraseñas comunes.")

    # 3️⃣ Calcular puntuación
    puntuacion = 0
    if len(password) >= 8: puntuacion += 1
    if tiene_digito: puntuacion += 1
    if tiene_mayuscula: puntuacion += 1
    if tiene_minuscula: puntuacion += 1
    if tiene_simbolo: puntuacion += 1

    print("\nPuntuación:", puntuacion, "/ 5")

    if puntuacion <= 2:
        print("🔴 Contraseña débil")
    elif puntuacion == 3:
        print("🟠 Contraseña media")
    elif puntuacion == 4:
        print("🟢 Contraseña fuerte")
    else:
        print("🟣 Contraseña muy fuerte 💪")

