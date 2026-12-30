
# ============================================================
# 1. ENTENDER LOS BITS
# ============================================================

# Un bit solamente puede tener dos valores:
# 0 o 1.

bit = 1

print("BIT:")
print(bit)


# ============================================================
# 2. REPRESENTAR NUMEROS EN BINARIO
# ============================================================

# Nuestro sistema decimal utiliza diez símbolos:
# 0, 1, 2, 3, 4, 5, 6, 7, 8 y 9.
#
# El sistema binario solamente utiliza:
# 0 y 1.
#
# El número 13 en binario es 1101.

numero = 13

# Convertimos el número decimal a binario.
# format(..., "08b") muestra al menos 8 bits.
binario = format(numero, "08b")

print("\nNUMERO EN BINARIO:")
print("Decimal:", numero)
print("Binario:", binario)
print("Cantidad de bits:", len(binario))


# ============================================================
# 3. ENTENDER EL VALOR DE CADA BIT
# ============================================================

# Cada posición representa una potencia de 2.
#
# De derecha a izquierda:
# 1, 2, 4, 8, 16, 32, 64, 128.

print("\nVALOR DE CADA POSICION:")

for posicion in range(7, -1, -1):

    valor = 2 ** posicion

    # Extraemos el bit de esa posición.
    bit_actual = (numero >> posicion) & 1

    print(
        "Posicion:", posicion,
        "| Valor:", valor,
        "| Bit:", bit_actual
    )


# ============================================================
# 4. CONVERTIR UN TEXTO A BITS
# ============================================================

# Las computadoras representan los caracteres
# mediante números.
#
# UTF-8 permite convertir nuestro texto a bytes.
# Cada byte contiene 8 bits.

mensaje = "HOLA"

datos = mensaje.encode("utf-8")

print("\nMENSAJE ORIGINAL:")
print(mensaje)

print("\nREPRESENTACION EN BITS:")

for byte in datos:

    print(format(byte, "08b"))


# ============================================================
# 5. NUESTRO PRIMER CIFRADO: XOR
# ============================================================

# XOR es una operación lógica.
#
# Sus reglas son:
#
# 0 XOR 0 = 0
# 0 XOR 1 = 1
# 1 XOR 0 = 1
# 1 XOR 1 = 0
#
# Utilizaremos una clave de ejemplo.
# 42 en decimal equivale a 00101010 en binario.

clave = 42

print("\nCLAVE:")
print("Decimal:", clave)
print("Binario:", format(clave, "08b"))


# ============================================================
# 6. CIFRAR EL MENSAJE
# ============================================================

# Recorremos cada byte del mensaje.
# Aplicamos XOR entre el byte y nuestra clave.

mensaje_cifrado = bytearray()

for byte in datos:

    resultado = byte ^ clave

    mensaje_cifrado.append(resultado)

print("\nMENSAJE CIFRADO:")

for byte in mensaje_cifrado:

    print(format(byte, "08b"))


# ============================================================
# 7. DESCIFRAR EL MENSAJE
# ============================================================

# XOR tiene una propiedad interesante:
#
# Si aplicamos XOR dos veces con la misma clave,
# recuperamos el valor original.
#
# Por eso repetimos exactamente la operación.

mensaje_descifrado = bytearray()

for byte in mensaje_cifrado:

    resultado = byte ^ clave

    mensaje_descifrado.append(resultado)


# Convertimos nuevamente los bytes a texto.
texto_final = mensaje_descifrado.decode("utf-8")

print("\nMENSAJE DESCIFRADO:")
print(texto_final)


# ============================================================
# 8. COMPROBACION
# ============================================================

# Comprobamos que el mensaje recuperado
# sea exactamente igual al original.

if texto_final == mensaje:

    print("\nCORRECTO: recuperamos el mensaje original.")

else:

    print("\nERROR: los mensajes son diferentes.")
