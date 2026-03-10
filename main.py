from fastapi import FastAPI
import json

app = FastAPI(

              title="API de programacion Agentica - EPII DIURNO",
              description= "Elaborado por Andres Segura",
              version="1.0.0.",
              contact={
                      "name": "Andres Segura",
                      "email": afseguraa22@ul.edu.co",
}

}

# Exercise 1 - Crear variable nombre
@app.get("/exercise1")
def exercise1():
    nombre = "Andres"
    return {
        "exercise": 1,
        "resultado": f"El nombre es: {nombre}"
    }

# Exercise 2 - Sumar dos números
@app.get("/exercise2")
def exercise2(a: int = 5, b: int = 3):
    suma = a + b
    return {
        "exercise": 2,
        "resultado": f"La suma de {a} + {b} = {suma}"
    }

# Exercise 3 - Validar número par
@app.get("/exercise3")
def exercise3(numero: int = 4):
    if numero % 2 == 0:
        resultado = "par"
    else:
        resultado = "impar"
    
    return {
        "exercise": 3,
        "resultado": f"El número {numero} es {resultado}"
    }

# Exercise 4 - Recorrer lista
@app.get("/exercise4")
def exercise4():
    lista = ["manzana", "banana", "pera"]
    return {
        "exercise": 4,
        "resultado": lista
    }

# Exercise 5 - Función multiplicar
def multiplicar(a: int, b: int):
    return a * b

@app.get("/exercise5")
def exercise5(a: int = 2, b: int = 3):
    resultado = multiplicar(a, b)
    return {
        "exercise": 5,
        "resultado": f"{a} x {b} = {resultado}"
    }

# Exercise 6 - Diccionario persona
@app.get("/exercise6")
def exercise6():
    persona = {
        "nombre": "Ana",
        "edad": 20,
        "ciudad": "Bogotá"
    }
    
    return {
        "exercise": 6,
        "resultado": persona
    }

# Exercise 7 - Mostrar claves
@app.get("/exercise7")
def exercise7():
    persona = {
        "nombre": "Ana",
        "edad": 20,
        "ciudad": "Bogotá"
    }
    
    claves = list(persona.keys())
    
    return {
        "exercise": 7,
        "resultado": claves
    }

# Exercise 8 - Clase Producto
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

@app.get("/exercise8")
def exercise8():
    producto = Producto("Laptop", 1200)
    
    return {
        "exercise": 8,
        "resultado": {
            "nombre": producto.nombre,
            "precio": producto.precio
        }
    }

# Exercise 9 - Try Except
@app.get("/exercise9")
def exercise9(divisor: int = 0):
    try:
        resultado = 10 / divisor
        
        return {
            "exercise": 9,
            "resultado": resultado
        }
        
    except Exception as e:
        
        return {
            "exercise": 9,
            "error": str(e)
        }

# Exercise 10 - Lista del 1 al 10
@app.get("/exercise10")
def exercise10():
    lista = list(range(1, 11))
    
    return {
        "exercise": 10,
        "resultado": lista
    }

# Exercise 11 - Duplicar lista
@app.get("/exercise11")
def exercise11():
    lista = [1, 2, 3, 4, 5]
    duplicada = [x * 2 for x in lista]
    
    return {
        "exercise": 11,
        "resultado": duplicada
    }

# Exercise 12 - Mayor de dos números
@app.get("/exercise12")
def exercise12(a: int = 7, b: int = 5):
    
    if a > b:
        mayor = a
    else:
        mayor = b
    
    return {
        "exercise": 12,
        "resultado": f"El mayor es {mayor}"
    }

# Exercise 13 - Leer archivo
@app.get("/exercise13")
def exercise13():
    
    try:
        with open("archivo.txt", "r") as f:
            contenido = f.read()
            
        return {
            "exercise": 13,
            "resultado": contenido
        }
        
    except FileNotFoundError:
        
        return {
            "exercise": 13,
            "error": "Archivo no encontrado"
        }

# Exercise 14 - Dict a JSON
@app.get("/exercise14")
def exercise14():
    
    persona = {
        "nombre": "Carlos",
        "edad": 25,
        "ciudad": "Medellín"
    }
    
    json_data = json.dumps(persona)
    
    return {
        "exercise": 14,
        "resultado": json_data
    }
