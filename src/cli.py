import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db.models import Torneo, Equipo, Jugador, Partido, Evento, init_db

# Configuración de la sesión (Misma lógica que en main.py)
engine = create_engine('sqlite:///caimaneros.db')
Session = sessionmaker(bind=engine)
session = Session()

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN CAIMANEROS ---")
    print("1. Ver Equipos")
    print("2. Agregar Nuevo Equipo")
    print("3. Agregar Jugador a un Equipo")
    print("4. Registrar Resultado de Partido")
    print("5. Salir")
    return input("Seleccione una opción: ")

def ver_equipos():
    equipos = session.query(Equipo).all()
    if not equipos:
        print("\n[!] No hay equipos registrados.")
    else:
        print("\n--- LISTA DE EQUIPOS ---")
        for eq in equipos:
            n_jugadores = len(eq.jugadores)
            print(f"ID: {eq.id} | {eq.nombre} ({n_jugadores} jugadores)")

def agregar_equipo():
    nombre = input("Nombre del equipo: ")
    # Asignamos al primer torneo por defecto para este ejemplo
    torneo = session.query(Torneo).first()
    if not torneo:
        print("[Error] No hay torneos creados. Ejecuta main.py primero.")
        return

    nuevo_equipo = Equipo(nombre=nombre, torneo=torneo)
    session.add(nuevo_equipo)
    session.commit()
    print(f"[OK] Equipo '{nombre}' agregado correctamente.")

def agregar_jugador():
    ver_equipos()
    try:
        equipo_id = int(input("\nID del equipo al que pertenece: "))
        nombre = input("Nombre del jugador: ")
        dorsal = int(input("Dorsal (número): "))
        posicion = input("Posición (ej. Delantero): ")
        
        jugador = Jugador(nombre=nombre, dorsal=dorsal, posicion=posicion, equipo_id=equipo_id)
        session.add(jugador)
        session.commit()
        print(f"[OK] Jugador {nombre} agregado.")
    except ValueError:
        print("[Error] Ingrese datos válidos.")

def registrar_partido():
    ver_equipos()
    try:
        id_local = int(input("\nID Equipo LOCAL: "))
        id_visitante = int(input("ID Equipo VISITANTE: "))
        
        goles_local = int(input(f"Goles Local (ID {id_local}): "))
        goles_visitante = int(input(f"Goles Visitante (ID {id_visitante}): "))
        
        partido = Partido(
            equipo_local_id=id_local,
            equipo_visitante_id=id_visitante,
            goles_local=goles_local,
            goles_visitante=goles_visitante
        )
        session.add(partido)
        session.commit()
        print(f"[OK] Partido registrado: Local {goles_local} - {goles_visitante} Visitante")
    except Exception as e:
        print(f"[Error] Algo salió mal: {e}")

def main():
    while True:
        opcion = mostrar_menu()
        
        if opcion == '1':
            ver_equipos()
        elif opcion == '2':
            agregar_equipo()
        elif opcion == '3':
            agregar_jugador()
        elif opcion == '4':
            registrar_partido()
        elif opcion == '5':
            print("Saliendo...")
            sys.exit()
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()