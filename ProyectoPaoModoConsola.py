#Proyecto de Pao
import random


mTableroJugador1 = []#list()  # El tablero del jugador 1
mTableroJugador2 = []#list()  # El tablero del jugador 2.

mTableroGlobal = list()

diccionarioCulebras = {12: 2, 8: 6, 16: 11, 20: 9, 24: 16, 25: 21, 34: 10}  # Sitios donde estan las culebras.
diccionarioEscaleras = {4: 21, 7: 17, 21: 25, 24: 31, 29: 32, 27: 34}  # Sitios donde existen escaleras.


for a in range(36):
    if a == 0:
        mTableroGlobal.append("Inicio")
    elif a == 35:
        mTableroGlobal.append("Fin")
    else:
        mTableroGlobal.append("")

mTableroJugador1[:] = mTableroGlobal[:]
mTableroJugador2 [:]= mTableroGlobal[:]

##########################################################
hayCulebra = 0


def verCulebras(id_de_su_posicion_en_el_tablero):
    global hayCulebra  # Se indica que se va a modificar la variable.
    hayCulebra = 0
    try:
        # Si el id corresponde con el id del diccionario entonces retorna la respuesta.
        p = diccionarioCulebras[id_de_su_posicion_en_el_tablero]
        print(f"{'Su posicion '}{id_de_su_posicion_en_el_tablero}{', se ha encontrado una culebra hacia'} {p} ")
        print(f"{'Su posicion '}{id_de_su_posicion_en_el_tablero}{', se ha encontrado una culebra hacia'} {p} ")
        hayCulebra = 1
        return p
    except:
        # Sino retorna la misma posicion.
        hayCulebra = 0
        return id_de_su_posicion_en_el_tablero


hayEscalera = 0


def verEscalera(id_de_su_posicion_en_el_tablero):
    global hayEscalera
    hayEscalera = 0
    try:
        # Si el id corresponde con el id del diccionario entonces retorna la respuesta.
        p = diccionarioEscaleras[id_de_su_posicion_en_el_tablero]
        print(f"{'Su posicion '}{id_de_su_posicion_en_el_tablero}{', se ha encontrado una escalera hacia'} {p} ")
        print(f"{'Su posicion '}{id_de_su_posicion_en_el_tablero}{', se ha encontrado una escalera hacia'} {p} ")
        hayEscalera = 1
        return p
    except:
        # Sino retorna la misma posicion.
        hayEscalera = 0
        return id_de_su_posicion_en_el_tablero


class Jugador:
    def dadoDeNumeros(self):
        return random.randrange(1, 6, 1)

    pasos_del_jugador1 = 0
    pasos_del_jugador2 = 0


jugador1 = Jugador

jugador_ganador = ""
fin_del_juego = 0


def comprovarGanador():
    def escribir(Nombre_del_ganador, Nombre_del_perdedor):
        f = open("A.txt", "w")
        f.write(f"{'El ganador es '}{Nombre_del_ganador}")
        f.write("\n")
        f.write(f"{'El perdedor es '}{Nombre_del_perdedor}")
        f.close()
        print ("En una rchivo de texto llamado A.txt se ha escrito quien gano y quien perdio.")

    global jugador_ganador
    global fin_del_juego
    if mTableroJugador1[35] == 1:
        jugador_ganador = "jugador1"
        print("El jugador 1 ha ganado.")
        fin_del_juego = 1
        escribir("Jugador 1", "Jugador 2")
    else:
        print("Todavia no llega ningun jugador a la meta.")

    if mTableroJugador2[35] == 1:
        jugador_ganador = "jugador2"
        print("El jugador 2 ha ganado.")
        fin_del_juego = 1
        escribir("Jugador 2", "Jugador 1")
    else:
        print("Todavia no llega ningun jugador a la meta.")


def ponerCulebras_y_escaleras(valor):
    c = verCulebras(valor)
    if hayCulebra == 1:
        return f"{valor}{'-->culebra hacia '}{c}"
    e = verEscalera(valor)
    if hayEscalera == 1:
        return f"{valor}{'-->escalera hacia '}{e}"
    return valor


def eveJugador1():
    print( f"{'El jugador 1 esta en la posicion '}{jugador1.pasos_del_jugador1}")


def eveJugador2():
    print(f"{'El jugador 2 en la posicion '}{jugador1.pasos_del_jugador2}")


def moverJugador1():
    global jugador1
    if fin_del_juego == 0:
        mTableroJugador1[jugador1.pasos_del_jugador1] = 0  # Indica que el jugador ya no esta en esta casilla.
        jugador1.pasos_del_jugador1 += jugador1.dadoDeNumeros(self=Jugador)
        if jugador1.pasos_del_jugador1 >= 36:  # Esto evita que sobrepase el vector.
            jugador1.pasos_del_jugador1 = 35
        jugador1.pasos_del_jugador1 = verCulebras(jugador1.pasos_del_jugador1)
        jugador1.pasos_del_jugador1 = verEscalera(jugador1.pasos_del_jugador1)
        mTableroJugador1[jugador1.pasos_del_jugador1] = 1  # Indica que el jugador se ha movido a esta nueva casilla.
        print(f"{'Turno del jugador 1 posicion = '}{jugador1.pasos_del_jugador1}")

        comprovarGanador()
        return jugador1.pasos_del_jugador1


jugador2 = Jugador


def moverJugador2():
    global jugador2
    if fin_del_juego == 0:
        mTableroJugador2[jugador2.pasos_del_jugador2] = 0
        jugador2.pasos_del_jugador2 += jugador2.dadoDeNumeros(self=Jugador)
        if jugador2.pasos_del_jugador2 >= 36:  # Esto evita que sobrepase el vector.
            jugador2.pasos_del_jugador2 = 35
        jugador2.pasos_del_jugador2 = verCulebras(jugador1.pasos_del_jugador2)
        jugador2.pasos_del_jugador2 = verEscalera(jugador1.pasos_del_jugador2)
        mTableroJugador2[jugador2.pasos_del_jugador2] = 1
        print(f"{'Turno del jugador 2 posicion ='}{jugador2.pasos_del_jugador2}")
        comprovarGanador()
        return jugador2.pasos_del_jugador2

j1 = 1
j2 = 0


def eveTurnoDelJugador1():
    if j1 == 1:
        print( "Turno del jugador 1")
        moverJugador1()

        global j2  # Modificando una variable global.
        j2 = 1


def eveTurnoDelJugador2():
    if j2 == 1:
        print("Turno del jugador 2")
        moverJugador2()

        global j1  # Modificando una variable global.
        j1 = 1

cuatroSaltosDeLinea="\n\n\n\n"
menuTurnos="Este es el menu de turnos de los jugadores.\nElija un numero que corresponda a su turno.\n1) Turno del jugador 1\n2)Turno del jugador 2\n3)Salir"
parar="0"
while parar!="Salir":
    print(cuatroSaltosDeLinea)
    print(menuTurnos)
    opcionElegida="0" #Variable de texto.
    opcionElegida=input("Escriba el numero del item del menu.\n")
    if opcionElegida=="1": #Jugador 1
        eveTurnoDelJugador1()
    if opcionElegida=="2": #Jugador 2
        eveTurnoDelJugador2()
    if opcionElegida == "3":
        parar="Salir"
        print("El juego ha terminado.")
print(cuatroSaltosDeLinea)