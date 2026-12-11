def validate(password):
    # Lista para guardar mensajes de errores
    errores = []

    # Regla 6: Longitud mínima de 8 caracteres
    if len(password) < 8:
        errores.append("❌ Debe tener al menos 8 caracteres")

    # Regla 3: Al menos una mayúscula
    if not any(c.isupper() for c in password):
        errores.append("❌ Debe tener al menos una letra MAYÚSCULA")

    # Regla 4: Al menos una minúscula
    if not any(c.islower() for c in password):
        errores.append("❌ Debe tener al menos una letra minúscula")

    # Regla 5: Al menos un número
    if not any(c.isdigit() for c in password):
        errores.append("❌ Debe tener al menos un número")

    # Regla 1: No secuencia de números consecutivos (3 o más)
    numeros = "0123456789"
    for i in range(len(numeros) - 2):
        secuencia = numeros[i:i+3]
        if secuencia in password:
            errores.append("❌ No se permiten secuencias de números (ej: 123)")
            break

    # Regla 2: No secuencia de letras consecutivas (3 o más)
    letras = "abcdefghijklmnopqrstuvwxyz"
    for i in range(len(letras) - 2):
        secuencia = letras[i:i+3]
        if secuencia in password.lower():
            errores.append("❌ No se permiten secuencias de letras (ej: abc)")
            break

    # Resultado final
    if len(errores) == 0:
        print("✅ ¡Contraseña VÁLIDA!")
        return True
    else:
        print("\n⚠️ La contraseña NO cumple los requisitos:")
        for error in errores:
            print(error)
        return False


# ================== PRUEBAS ==================
if __name__ == "__main__":
    print("=== Prueba 1: 123456789 ===")
    validate("123456789")

    print("\n=== Prueba 2: MiPass99 ===")
    validate("MiPass99")

    print("\n=== Prueba 3: Abc12345 ===")
    validate("Abc12345")

    print("\n=== Prueba 4: HolaMundo2026 ===")
    validate("HolaMundo2026")
