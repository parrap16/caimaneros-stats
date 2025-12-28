# src/main.py
from db.models import init_db, Session, Torneo, Equipo, Jugador

def main():
    print("Iniciando sistema Caimaneros Stats...")
    
    # 1. Crear la Base de Datos física
    init_db()
    
    session = Session()
    
    # 2. Verificar si ya tenemos datos para no duplicar
    if not session.query(Torneo).first():
        print("Base de datos vacía. Creando datos de prueba...")
        
        # Crear Torneo
        torneo = Torneo(nombre="Copa URBE 2025", organizador="Centro de Estudiantes")
        
        # Crear Equipos
        equipo_a = Equipo(nombre="Ingenieros FC", torneo=torneo)
        
        # Crear Jugador (Datos ficticios)
        jugador = Jugador(
            nombre="Sebastián Parra", 
            dorsal=10, 
            posicion="Medio Ofensivo", 
            equipo=equipo_a
        )
        
        session.add(torneo) # Al guardar el torneo, SQLAlchemy guarda los hijos (equipos/jugadores) automáticamente
        session.commit()
        print("¡Datos creados exitosamente!")
    else:
        print("La base de datos ya existe y tiene datos.")

    # 3. Leer los datos (Query)
    mis_jugadores = session.query(Jugador).all()
    print("\n--- JUGADORES REGISTRADOS ---")
    for j in mis_jugadores:
        print(f"{j.nombre} (#{j.dorsal}) - {j.equipo.nombre}")

if __name__ == "__main__":
    main()