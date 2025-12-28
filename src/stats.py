import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db.models import Equipo, Partido, Torneo

# Configuración de DB
engine = create_engine('sqlite:///caimaneros.db')
Session = sessionmaker(bind=engine)
session = Session()

def calcular_tabla_posiciones():
    # 1. Obtener todos los equipos y partidos
    equipos = session.query(Equipo).all()
    partidos = session.query(Partido).all()
    
    if not equipos:
        print("No hay equipos registrados.")
        return

    # 2. Inicializar estructura de datos (Diccionario)
    tabla = []
    for equipo in equipos:
        tabla.append({
            'Equipo': equipo.nombre,
            'PJ': 0,  # Partidos Jugados
            'G': 0,   # Ganados
            'E': 0,   # Empatados
            'P': 0,   # Perdidos
            'GF': 0,  # Goles a Favor
            'GC': 0,  # Goles en Contra
            'DG': 0,  # Diferencia de Gol
            'Pts': 0  # Puntos
        })
    
    # Convertimos a DataFrame de Pandas para manipular fácil
    df = pd.DataFrame(tabla)
    df.set_index('Equipo', inplace=True)

    # 3. Procesar cada partido (El algoritmo)
    for p in partidos:
        # Buscamos los nombres de los equipos
        local = session.query(Equipo).get(p.equipo_local_id).nombre
        visitante = session.query(Equipo).get(p.equipo_visitante_id).nombre
        
        goles_local = p.goles_local
        goles_visitante = p.goles_visitante

        # Actualizar estadísticas básicas
        df.loc[local, 'PJ'] += 1
        df.loc[visitante, 'PJ'] += 1
        df.loc[local, 'GF'] += goles_local
        df.loc[local, 'GC'] += goles_visitante
        df.loc[visitante, 'GF'] += goles_visitante
        df.loc[visitante, 'GC'] += goles_local

        # Lógica de Puntos (3 por victoria, 1 por empate)
        if goles_local > goles_visitante:
            df.loc[local, 'G'] += 1
            df.loc[local, 'Pts'] += 3
            df.loc[visitante, 'P'] += 1
        elif goles_visitante > goles_local:
            df.loc[visitante, 'G'] += 1
            df.loc[visitante, 'Pts'] += 3
            df.loc[local, 'P'] += 1
        else:
            df.loc[local, 'E'] += 1
            df.loc[local, 'Pts'] += 1
            df.loc[visitante, 'E'] += 1
            df.loc[visitante, 'Pts'] += 1

    # 4. Calcular Diferencia de Gol
    df['DG'] = df['GF'] - df['GC']

    # 5. Ordenar la tabla (Primero por Puntos, luego por Diferencia de Gol)
    df = df.sort_values(by=['Pts', 'DG'], ascending=False)

    print("\n--- TABLA DE POSICIONES CAIMANEROS ---")
    print(df)
    
    return df

if __name__ == "__main__":
    calcular_tabla_posiciones()