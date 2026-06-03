from django.shortcuts import render

# NUESTRA FUNCIÓN DE ORDEN SUPERIOR ADICIONAL
# Es una función de orden superior porque recibe otra función ('condicion') como parámetro
def mi_filtro_personalizado(condicion, lista):
    resultado = []
    for x in lista:
        if condicion(x):
            resultado.append(x)
    return resultado

def analizador_view(request):
    contexto = {}
    
    # Verificamos si el usuario envió el formulario por método POST
    if request.method == 'POST':
        entrada = request.POST.get('numeros', '')
        
        if entrada.strip():  # Validar que no esté vacío
            try:
                # 1. USO DE MAP Y LAMBDA: Convertimos el texto separado por comas en una lista de enteros
                lista_numeros = list(map(lambda x: int(x.strip()), entrada.split(',')))
                
                # 2. Cálculos básicos utilizando funciones integradas de Python
                suma_total = sum(lista_numeros)
                promedio = suma_total / len(lista_numeros) if lista_numeros else 0
                numero_mayor = max(lista_numeros)
                numero_menor = min(lista_numeros)
                
                # 3. USO DE FILTER Y LAMBDA: Separación de números pares e impares
                numeros_pares = list(filter(lambda x: x % 2 == 0, lista_numeros))
                numeros_impares = list(filter(lambda x: x % 2 != 0, lista_numeros))
                
                # 4. USO DE MAP Y LAMBDA: Elevar todos los elementos al cuadrado
                numeros_cuadrados = list(map(lambda x: x ** 2, lista_numeros))
                
                # 5. USO DE FUNCIÓN DE ORDEN SUPERIOR: Filtramos números mayores que 10
                # Le pasamos una expresión lambda evaluadora como argumento
                mayores_que_diez = mi_filtro_personalizado(lambda x: x > 10, lista_numeros)
                
                # Empaquetamos todas las respuestas dentro del diccionario de contexto
                contexto = {
                    'entrada_usuario': entrada,
                    'mostrar_resultados': True,
                    'lista_original': lista_numeros,
                    'suma': suma_total,
                    'promedio': round(promedio, 2),
                    'mayor': numero_mayor,
                    'menor': numero_menor,
                    'pares': numeros_pares,
                    'impares': numeros_impares,
                    'cuadrados': numeros_cuadrados,
                    'mayores_a_diez': mayores_que_diez
                }
            except ValueError:
                # Si el usuario ingresa letras o caracteres que no sean números
                contexto = {
                    'entrada_usuario': entrada,
                    'mostrar_resultados': True,
                    'error': "Error: Por favor, ingrese únicamente números válidos separados por comas."
                }
                
    return render(request, 'index.html', context=contexto)