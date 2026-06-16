# ============================================================
# PROYECTO 3: KATAS DE PYTHON
# ============================================================
# Autor: Alejandro Criado Pérez
# Descripción: Resolución de las 40 katas de Python del máster.
# Se demuestran: tipos básicos, estructuras de datos, condicionales,
# bucles, funciones, clases, módulos y buenas prácticas.
# ============================================================

from functools import reduce
import math


# ============================================================
# KATA 1
# Escribe una función que reciba una cadena de texto como parámetro
# y devuelva un diccionario con las frecuencias de cada letra en la
# cadena. Los espacios no deben ser considerados.
# ============================================================
def frecuencia_letras(cadena):
    frecuencias = {}
    for letra in cadena:
        if letra != " ":
            # dict.get(clave, valor_por_defecto) evita comprobar si la clave existe
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

print("KATA 1:", frecuencia_letras("hello world"))


# ============================================================
# KATA 2
# Dada una lista de números, obtén una nueva lista con el doble
# de cada valor. Usa la función map().
# ============================================================
def doblar_valores(numeros):
    return list(map(lambda x: x * 2, numeros))

print("KATA 2:", doblar_valores([1, 2, 3, 4, 5]))


# ============================================================
# KATA 3
# Escribe una función que tome una lista de palabras y una palabra
# objetivo como parámetros. La función debe devolver una lista con
# todas las palabras que contengan la palabra objetivo.
# ============================================================
def palabras_que_contienen(lista, objetivo):
    return [palabra for palabra in lista if objetivo in palabra]

print("KATA 3:", palabras_que_contienen(["python", "javascript", "typescript", "kotlin"], "script"))


# ============================================================
# KATA 4
# Genera una función que calcule la diferencia entre los valores
# de dos listas. Usa la función map().
# ============================================================
def diferencia_listas(lista1, lista2):
    # map() acepta múltiples iterables: aplica la función en paralelo
    return list(map(lambda a, b: a - b, lista1, lista2))

print("KATA 4:", diferencia_listas([10, 20, 30], [1, 5, 10]))


# ============================================================
# KATA 5
# Escribe una función que tome una lista de números y un valor
# opcional nota_aprobado (por defecto 5). Devuelve una tupla
# con la media y el estado ("aprobado" / "suspenso").
# ============================================================
def calcular_media(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

print("KATA 5:", calcular_media([4, 6, 7, 5]))
print("KATA 5:", calcular_media([3, 2, 4]))


# ============================================================
# KATA 6
# Escribe una función que calcule el factorial de un número
# de manera recursiva.
# ============================================================
def factorial(n):
    # Caso base: factorial de 0 o 1 es 1 (detiene la recursión)
    if n <= 1:
        return 1
    # Caso recursivo: n * factorial del anterior
    return n * factorial(n - 1)

print("KATA 6:", factorial(5))   # 120
print("KATA 6:", factorial(0))   # 1


# ============================================================
# KATA 7
# Genera una función que convierta una lista de tuplas a una lista
# de strings. Usa la función map().
# ============================================================
def tuplas_a_strings(lista_tuplas):
    # str() convierte cualquier tipo a su representación textual
    return list(map(str, lista_tuplas))

print("KATA 7:", tuplas_a_strings([(1, 2), (3, 4), (5, 6)]))


# ============================================================
# KATA 8
# Escribe un programa que pida al usuario dos números e intente
# dividirlos. Maneja ValueError (no numérico) y ZeroDivisionError.
# ============================================================
def dividir_numeros():
    try:
        a = float(input("Introduce el dividendo: "))
        b = float(input("Introduce el divisor: "))
        resultado = a / b
        print(f"División exitosa: {a} / {b} = {resultado}")
    except ValueError:
        print("Error: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir por cero.")

# dividir_numeros()  # Descomentar para ejecutar interactivamente


# ============================================================
# KATA 9
# Escribe una función que tome una lista de mascotas y devuelva
# una nueva lista excluyendo las prohibidas en España. Usa filter().
# ============================================================
def filtrar_mascotas(mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))

print("KATA 9:", filtrar_mascotas(["Perro", "Mapache", "Gato", "Tigre", "Conejo"]))


# ============================================================
# KATA 10
# Escribe una función que calcule el promedio de una lista.
# Si está vacía, lanza una excepción personalizada.
# ============================================================
class ListaVaciaError(Exception):
    """Excepción personalizada para listas vacías."""
    pass

def promedio_con_excepcion(numeros):
    if not numeros:
        raise ListaVaciaError("La lista no puede estar vacía para calcular el promedio.")
    return sum(numeros) / len(numeros)

try:
    print("KATA 10:", promedio_con_excepcion([10, 20, 30]))
    print("KATA 10:", promedio_con_excepcion([]))
except ListaVaciaError as e:
    print(f"KATA 10 Error: {e}")


# ============================================================
# KATA 11
# Escribe un programa que pida la edad al usuario. Maneja los
# casos de valor no numérico o fuera de rango (< 0 o > 120).
# ============================================================
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            # Lanzamos un ValueError propio con mensaje claro
            raise ValueError("La edad debe estar entre 0 y 120.")
        print(f"Edad válida: {edad}")
    except ValueError as e:
        print(f"Error: {e}")

# pedir_edad()  # Descomentar para ejecutar interactivamente


# ============================================================
# KATA 12
# Genera una función que, al recibir una frase, devuelva una lista
# con la longitud de cada palabra. Usa la función map().
# ============================================================
def longitud_palabras(frase):
    return list(map(len, frase.split()))

print("KATA 12:", longitud_palabras("Hola mundo desde Python"))


# ============================================================
# KATA 13
# Genera una función que, para un conjunto de caracteres, devuelva
# una lista de tuplas (mayúscula, minúscula) sin letras repetidas.
# Usa la función map().
# ============================================================
def mayusculas_minusculas(caracteres):
    # set() elimina los duplicados antes de procesar
    unicos = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), unicos))

print("KATA 13:", mayusculas_minusculas("aabbccdd"))


# ============================================================
# KATA 14
# Crea una función que retorne las palabras de una lista que
# comiencen con una letra en específico. Usa filter().
# ============================================================
def palabras_por_letra(palabras, letra):
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))

print("KATA 14:", palabras_por_letra(["Ana", "Belen", "Alberto", "Carlos", "Andres"], "a"))


# ============================================================
# KATA 15
# Crea una función lambda que sume 3 a cada número de una lista.
# ============================================================
sumar_tres = lambda lista: list(map(lambda x: x + 3, lista))
print("KATA 15:", sumar_tres([1, 2, 3, 4, 5]))


# ============================================================
# KATA 16
# Escribe una función que tome una cadena y un entero n y devuelva
# una lista de palabras más largas que n. Usa filter().
# ============================================================
def palabras_mas_largas(cadena, n):
    return list(filter(lambda p: len(p) > n, cadena.split()))

print("KATA 16:", palabras_mas_largas("Hola desde el mundo de Python", 4))


# ============================================================
# KATA 17
# Crea una función que tome una lista de dígitos y devuelva el
# número correspondiente. Ej: [5,7,2] -> 572. Usa reduce().
# ============================================================
def digitos_a_numero(digitos):
    # Cada iteración desplaza el acumulador un decimal y añade el dígito
    return reduce(lambda acc, d: acc * 10 + d, digitos)

print("KATA 17:", digitos_a_numero([5, 7, 2]))   # 572


# ============================================================
# KATA 18
# Crea una lista de diccionarios con información de estudiantes
# (nombre, edad, calificación) y usa filter para los que tengan
# calificación >= 90.
# ============================================================
estudiantes = [
    {"nombre": "Ana",    "edad": 20, "calificacion": 95},
    {"nombre": "Luis",   "edad": 22, "calificacion": 85},
    {"nombre": "Maria",  "edad": 21, "calificacion": 92},
    {"nombre": "Carlos", "edad": 23, "calificacion": 78},
]

aprobados_90 = list(filter(lambda e: e["calificacion"] >= 90, estudiantes))
print("KATA 18:", aprobados_90)


# ============================================================
# KATA 19
# Crea una función lambda que filtre los números impares de una lista.
# ============================================================
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))
print("KATA 19:", filtrar_impares([1, 2, 3, 4, 5, 6, 7]))


# ============================================================
# KATA 20
# Para una lista con elementos integer y string, obtén una nueva
# lista solo con los valores int. Usa filter().
# ============================================================
def solo_enteros(lista):
    # Usamos type(x) == int en lugar de isinstance para excluir bool,
    # ya que bool hereda de int y isinstance(True, int) devuelve True
    return list(filter(lambda x: type(x) == int, lista))

print("KATA 20:", solo_enteros([1, "hola", 2, True, "mundo", 3]))


# ============================================================
# KATA 21
# Crea una función que calcule el cubo de un número mediante lambda.
# ============================================================
cubo = lambda x: x ** 3
print("KATA 21:", cubo(3))   # 27
print("KATA 21:", cubo(4))   # 64


# ============================================================
# KATA 22
# Dada una lista numérica, obtén el producto total. Usa reduce().
# ============================================================
def producto_total(numeros):
    return reduce(lambda acc, x: acc * x, numeros)

print("KATA 22:", producto_total([1, 2, 3, 4, 5]))   # 120


# ============================================================
# KATA 23
# Concatena una lista de palabras. Usa reduce().
# ============================================================
def concatenar_palabras(palabras):
    return reduce(lambda acc, p: acc + " " + p, palabras)

print("KATA 23:", concatenar_palabras(["Hola", "mundo", "desde", "Python"]))


# ============================================================
# KATA 24
# Calcula la diferencia total en los valores de una lista. Usa reduce().
# ============================================================
def diferencia_total(numeros):
    return reduce(lambda acc, x: acc - x, numeros)

print("KATA 24:", diferencia_total([100, 20, 15, 5]))   # 60


# ============================================================
# KATA 25
# Crea una función que cuente el número de caracteres en una cadena.
# ============================================================
def contar_caracteres(cadena):
    return len(cadena)

print("KATA 25:", contar_caracteres("Hola mundo"))   # 10


# ============================================================
# KATA 26
# Crea una función lambda que calcule el resto de la división
# entre dos números dados.
# ============================================================
resto = lambda a, b: a % b
print("KATA 26:", resto(17, 5))   # 2


# ============================================================
# KATA 27
# Crea una función que calcule el promedio de una lista de números.
# ============================================================
def promedio(numeros):
    return sum(numeros) / len(numeros)

print("KATA 27:", promedio([10, 20, 30, 40, 50]))   # 30.0


# ============================================================
# KATA 28
# Crea una función que busque y devuelva el primer elemento
# duplicado en una lista dada.
# ============================================================
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        # Si el elemento ya está en el set, es el primer duplicado
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

print("KATA 28:", primer_duplicado([1, 2, 3, 2, 4, 1]))   # 2


# ============================================================
# KATA 29
# Crea una función que convierta una variable en string y enmascare
# todos los caracteres con '#' excepto los últimos cuatro.
# ============================================================
def enmascarar(valor):
    cadena = str(valor)
    if len(cadena) <= 4:
        return cadena
    # Reemplazamos los primeros (len - 4) caracteres por '#'
    return "#" * (len(cadena) - 4) + cadena[-4:]

print("KATA 29:", enmascarar(1234567890))        # ######7890
print("KATA 29:", enmascarar("mi-tarjeta-123"))  # ##########-123


# ============================================================
# KATA 30
# Crea una función que determine si dos palabras son anagramas,
# es decir, si están formadas por las mismas letras en diferente orden.
# ============================================================
def son_anagramas(palabra1, palabra2):
    # sorted() convierte el string en una lista de letras ordenadas
    # Si ambas ordenadas son iguales, son anagramas
    return sorted(palabra1.lower()) == sorted(palabra2.lower())

print("KATA 30:", son_anagramas("amor", "roma"))   # True
print("KATA 30:", son_anagramas("hola", "adios"))  # False


# ============================================================
# KATA 31
# Crea una función que solicite al usuario una lista de nombres y
# luego un nombre a buscar. Lanza excepción si no se encuentra.
# ============================================================
def buscar_nombre():
    try:
        entrada = input("Introduce nombres separados por comas: ")
        nombres = [n.strip() for n in entrada.split(",")]
        buscar = input("¿Qué nombre quieres buscar? ")
        if buscar not in nombres:
            raise ValueError(f"'{buscar}' no está en la lista.")
        print(f"'{buscar}' encontrado en la lista.")
    except ValueError as e:
        print(f"Error: {e}")

# buscar_nombre()  # Descomentar para ejecutar interactivamente


# ============================================================
# KATA 32
# Crea una función que tome un nombre completo y una lista de
# empleados y devuelva el puesto del empleado si lo encuentra.
# ============================================================
def buscar_empleado(nombre, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre:
            return empleado["puesto"]
    return "Esta persona no trabaja aquí."

empleados = [
    {"nombre": "Ana García",  "puesto": "Desarrolladora"},
    {"nombre": "Luis Pérez",  "puesto": "Diseñador"},
    {"nombre": "Maria López", "puesto": "Product Manager"},
]

print("KATA 32:", buscar_empleado("Ana García", empleados))
print("KATA 32:", buscar_empleado("Juan Nadie", empleados))


# ============================================================
# KATA 33
# Crea una función lambda que sume elementos correspondientes
# de dos listas dadas.
# ============================================================
sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))
print("KATA 33:", sumar_listas([1, 2, 3], [10, 20, 30]))   # [11, 22, 33]


# ============================================================
# KATA 34 - Clase Arbol
# Define un árbol genérico con tronco y ramas como atributos.
# Métodos: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
# ============================================================
class Arbol:
    def __init__(self):
        self.tronco = 1       # Longitud inicial del tronco
        self.ramas = []       # Lista vacía de ramas

    def crecer_tronco(self):
        """Aumenta la longitud del tronco en una unidad."""
        self.tronco += 1

    def nueva_rama(self):
        """Agrega una nueva rama de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self):
        """Aumenta en una unidad la longitud de todas las ramas."""
        # List comprehension para actualizar cada rama sin modificar la lista original con índices
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        """Elimina la rama en la posición indicada."""
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"No existe rama en la posición {posicion}.")

    def info_arbol(self):
        """Devuelve un diccionario con la información del árbol."""
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas":    len(self.ramas),
            "longitudes_ramas": self.ramas,
        }

# Caso de uso
arbol = Arbol()
arbol.crecer_tronco()    # b. Tronco: 1 -> 2
arbol.nueva_rama()       # c. Ramas: [1]
arbol.crecer_ramas()     # d. Ramas: [2]
arbol.nueva_rama()       # e. Ramas: [2, 1]
arbol.nueva_rama()       #    Ramas: [2, 1, 1]
arbol.quitar_rama(2)     # f. Elimina posición 2 -> Ramas: [2, 1]
print("KATA 34:", arbol.info_arbol())


# ============================================================
# KATA 35 - Clase UsuarioBanco
# Representa a un usuario con nombre, saldo y cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# ============================================================
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        """Sustrae dinero del saldo; lanza error si no hay suficiente."""
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente (saldo: {self.saldo}, solicitado: {cantidad}).")
        self.saldo -= cantidad
        print(f"{self.nombre} retiró {cantidad}. Saldo actual: {self.saldo}")

    def transferir_dinero(self, receptor, cantidad):
        """Transfiere dinero de este usuario a otro; lanza error si falla."""
        try:
            self.retirar_dinero(cantidad)
            receptor.saldo += cantidad
            print(f"Transferencia: {self.nombre} -> {receptor.nombre}: {cantidad}. Saldo {receptor.nombre}: {receptor.saldo}")
        except ValueError as e:
            print(f"Error en transferencia: {e}")

    def agregar_dinero(self, cantidad):
        """Aumenta el saldo del usuario."""
        self.saldo += cantidad
        print(f"{self.nombre} ingresó {cantidad}. Saldo actual: {self.saldo}")

# Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)
bob    = UsuarioBanco("Bob",     50, True)

bob.agregar_dinero(20)           # b. Bob: 50 + 20 = 70
bob.transferir_dinero(alicia, 80)  # c. Bob intenta enviar 80 (solo tiene 70) -> Error
alicia.retirar_dinero(50)        # d. Alicia: 100 - 50 = 50

print(f"KATA 35 - Saldo Alicia: {alicia.saldo}, Saldo Bob: {bob.saldo}")


# ============================================================
# KATA 36 - Función procesar_texto
# Procesa un texto según la opción: "contar", "reemplazar" o "eliminar".
# ============================================================
def contar_palabras(texto):
    """Cuenta las ocurrencias de cada palabra."""
    conteo = {}
    for palabra in texto.lower().split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo

def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    """Sustituye palabra_original por palabra_nueva en el texto."""
    return texto.replace(palabra_original, palabra_nueva)

def eliminar_palabra(texto, palabra):
    """Elimina todas las ocurrencias de una palabra del texto."""
    return " ".join(w for w in texto.split() if w.lower() != palabra.lower())

def procesar_texto(texto, opcion, *args):
    """
    Función principal que delega en las subfunciones según la opción.
    *args permite pasar argumentos variables según la operación elegida.
    """
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError(f"Opción desconocida: '{opcion}'. Usa 'contar', 'reemplazar' o 'eliminar'.")

# Caso de uso
texto_ejemplo = "el gato come y el perro come y el gato duerme"
print("KATA 36 contar:",     procesar_texto(texto_ejemplo, "contar"))
print("KATA 36 reemplazar:", procesar_texto(texto_ejemplo, "reemplazar", "gato", "pájaro"))
print("KATA 36 eliminar:",   procesar_texto(texto_ejemplo, "eliminar", "y"))


# ============================================================
# KATA 37
# Genera un programa que indique si es de noche, de día o de tarde
# según la hora proporcionada por el usuario.
# ============================================================
def momento_del_dia(hora):
    if 6 <= hora < 13:
        return "Es de día."
    elif 13 <= hora < 21:
        return "Es de tarde."
    else:
        return "Es de noche."

# hora = int(input("Introduce la hora (0-23): "))  # Descomentar para interactivo
hora = 15
print("KATA 37:", momento_del_dia(hora))
print("KATA 37:", momento_del_dia(3))
print("KATA 37:", momento_del_dia(9))


# ============================================================
# KATA 38
# Determina la calificación en texto según la nota numérica.
# 0-69: insuficiente | 70-79: bien | 80-89: muy bien | 90-100: excelente
# ============================================================
def calificacion_texto(nota):
    if 0 <= nota <= 69:
        return "insuficiente"
    elif 70 <= nota <= 79:
        return "bien"
    elif 80 <= nota <= 89:
        return "muy bien"
    elif 90 <= nota <= 100:
        return "excelente"
    else:
        return "nota fuera de rango"

print("KATA 38:", calificacion_texto(55))   # insuficiente
print("KATA 38:", calificacion_texto(75))   # bien
print("KATA 38:", calificacion_texto(85))   # muy bien
print("KATA 38:", calificacion_texto(97))   # excelente


# ============================================================
# KATA 39
# Escribe una función que tome una figura ("rectangulo", "circulo"
# o "triangulo") y una tupla de datos y calcule el área.
# ============================================================
def calcular_area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2   # math.pi da mayor precisión que 3.14
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError(f"Figura desconocida: '{figura}'.")

print("KATA 39 rectangulo:", calcular_area("rectangulo", (5, 3)))
print("KATA 39 círculo:",    round(calcular_area("circulo", (4,)), 2))
print("KATA 39 triángulo:",  calcular_area("triangulo", (6, 4)))


# ============================================================
# KATA 40
# Programa que determina el monto final de una compra aplicando
# un cupón de descuento si el usuario lo tiene.
# ============================================================
def calcular_compra():
    try:
        precio = float(input("Introduce el precio original del artículo: "))
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")

        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

        if tiene_cupon in ("sí", "si"):
            cupon = float(input("Introduce el valor del cupón: "))
            if cupon > 0:
                precio_final = max(precio - cupon, 0)  # El precio no puede ser negativo
                print(f"Descuento aplicado: -{cupon}€")
            else:
                print("Cupón no válido (debe ser mayor que 0). No se aplica descuento.")
                precio_final = precio
        else:
            precio_final = precio

        print(f"Precio final de la compra: {precio_final:.2f}€")

    except ValueError as e:
        print(f"Error: {e}")

# calcular_compra()  # Descomentar para ejecutar interactivamente
