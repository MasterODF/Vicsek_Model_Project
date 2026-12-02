import numpy as np
import matplotlib.pyplot as plt
plt.ion()

NUM_PARTICULAS = 10
NUM_ITERACIONES = 50
DELTA_T = 0.1
VELOCIDAD = 1.0
L = 10
RADIO_INT = 1
ETA = 0.5






# FUNCIONES AUXILIARES
def plotear(campo_posiciones, campo_velocidades):
    plt.cla()
    plt.xlabel('X coordinate')
    plt.ylabel('Y coordinate')
    plt.title('Vicsek model simulation')
    plt.quiver(campo_posiciones[:, 0], campo_posiciones[:, 1],
               campo_velocidades[:, 0], campo_velocidades[:, 1])
    plt.xlim((0, L))
    plt.ylim((0, L))
    plt.pause(0.05)


def encontrar_vecinos(campo_posiciones, posicion, radio):
    distancias = (campo_posiciones[:, 0] - posicion[0])**2 + (campo_posiciones[:, 1] - posicion[1])**2
    mask = distancias <= radio**2
    return mask










# PROGRAMA PRINCIPAL
vec_posiciones = np.random.uniform(0, L, size=(NUM_PARTICULAS,2))

vec_angulos = np.random.uniform(-np.pi, np.pi, size= NUM_PARTICULAS)
vec_velocidades = VELOCIDAD * np.column_stack((np.cos(vec_angulos), np.sin(vec_angulos)))

for idx_iter in range(NUM_ITERACIONES):
    plotear(vec_posiciones, vec_velocidades)
    vec_posiciones = (vec_posiciones + vec_velocidades*DELTA_T)%L

    nuevos_angulos = np.empty(NUM_PARTICULAS)
    for i in range(NUM_PARTICULAS):
        mask = encontrar_vecinos(vec_posiciones, vec_posiciones[i], RADIO_INT)
        nuevos_angulos[i] = np.arctan2(np.mean(np.sin(vec_angulos), where=mask),
                                    np.mean(np.cos(vec_angulos), where=mask))
    vec_angulos = nuevos_angulos + np.random.uniform(-ETA*0.5, ETA*0.5, size = NUM_PARTICULAS)
    vec_velocidades = VELOCIDAD* np.column_stack((np.cos(vec_angulos), np.sin(vec_angulos)))


plt.ioff()
plt.show()