# Representacion de vectores: pendiente de implementar.
import numpy as np


# Posiciones articulares en metros
cadera = np.array([0.0, 0.10, 0.90])
rodilla = np.array([0.0, 0.10, 0.50])
tobillo = np.array([0.0, 0.10, 0.10])

# Mostrar posiciones
#print("Cadera:", cadera)
#print("Rodilla:", rodilla)
#print("Tobillo:", tobillo)


femur = rodilla - cadera

#print("Vector fémur:", femur)

longitud_femur = np.linalg.norm(femur)

print(f"Longitud del fémur: {longitud_femur:.2f} m")



import numpy as np

# Coordenadas de las articulaciones
# En Python los decimales se escriben con punto
cadera = np.array([0.00, 0.10, 0.80])
rodilla = np.array([0.24, 0.10, 0.48])
tobillo = np.array([0.00, 0.10, 0.16])

# 1. Vector desde la cadera hasta la rodilla
vector_femur = rodilla - cadera

# 2. Vector desde la rodilla hasta el tobillo
vector_tibia = tobillo - rodilla

# 3. Vector desde la cadera hasta el tobillo
vector_directo = tobillo - cadera

# 4. Longitud del fémur
longitud_femur = np.linalg.norm(vector_femur)

# 5. Longitud de la tibia
longitud_tibia = np.linalg.norm(vector_tibia)

# 6. Distancia directa entre la cadera y el tobillo
distancia_directa = np.linalg.norm(vector_directo)

# 7. Longitud total de los dos segmentos de la pierna
longitud_total = longitud_femur + longitud_tibia

# Mostrar los resultados
print("1. Vector cadera → rodilla:", vector_femur)
print("2. Vector rodilla → tobillo:", vector_tibia)
print("3. Vector cadera → tobillo:", vector_directo)
print(f"4. Longitud del fémur: {longitud_femur:.2f}")
print(f"5. Longitud de la tibia: {longitud_tibia:.2f}")
print(f"6. Distancia directa: {distancia_directa:.2f}")
print(f"7. Longitud total: {longitud_total:.2f}")