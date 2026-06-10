# Eliminar vocales de una cadena usando lambda + filter
cadena_original = "Python es super divertido"

eliminar_vocales = lambda s: ''.join(filter(lambda c: c.lower() not in 'aeiou', s))

cadena_sin_vocales = eliminar_vocales(cadena_original)

print("Cadena original:     ", cadena_original)
print("Cadena sin vocales:  ", cadena_sin_vocales)

# Contar caracteres de una cadena usando lambda
 = "Hello World Hola Mundo"

contar_caracteres = lambda s: len(s)
contar_sin_espacios = lambda s: len(s.replace(" ", ""))

total = contar_caracteres(cadena_conteo)
sin_espacios = contar_sin_espacios(cadena_conteo)

print("\nCadena:                     ", cadena_conteo)
print("Total de caracteres:        ", total)
print("Caracteres sin espacios:    ", sin_espacios)

# Validar si una cadena es traslación de otra
cadena_base = "abcdef"

# Tabla de traslación: cada letra se mapea a la siguiente del alfabeto
tabla_traslacion = str.maketrans("abcdefghijklmnopqrstuvwxyz",
                                  "bcdefghijklmnopqrstuvwxyza")

# Lambda que aplica la traslación
trasladar = lambda s, tabla: s.translate(tabla)

# Lambda que valida si una cadena es traslación de otra
es_traslacion = lambda original, candidata, tabla: trasladar(original, tabla) == candidata

cadena_trasladada = trasladar(cadena_base, tabla_traslacion)
cadena_falsa     = "xyzabc"

print("\nCadena base:                 ", cadena_base)
print("Cadena trasladada:           ", cadena_trasladada)
print(f"¿'{cadena_trasladada}' es traslación de '{cadena_base}'?",
      es_traslacion(cadena_base, cadena_trasladada, tabla_traslacion))
print(f"¿'{cadena_falsa}' es traslación de '{cadena_base}'?",
      es_traslacion(cadena_base, cadena_falsa, tabla_traslacion))
