# src/db/models.py
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime

Base = declarative_base()

# --- TUS TABLAS (MODELOS) ---

class Torneo(Base):
    __tablename__ = 'torneos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    organizador = Column(String)
    # Relación: Un torneo tiene muchos equipos
    equipos = relationship("Equipo", back_populates="torneo")

class Equipo(Base):
    __tablename__ = 'equipos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    torneo_id = Column(Integer, ForeignKey('torneos.id'))
    
    # Relaciones
    torneo = relationship("Torneo", back_populates="equipos")
    jugadores = relationship("Jugador", back_populates="equipo")

class Jugador(Base):
    __tablename__ = 'jugadores'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    dorsal = Column(Integer)
    posicion = Column(String) 
    equipo_id = Column(Integer, ForeignKey('equipos.id'))
    
    # Relaciones
    equipo = relationship("Equipo", back_populates="jugadores")
    eventos = relationship("Evento", back_populates="jugador")

class Partido(Base):
    __tablename__ = 'partidos'
    id = Column(Integer, primary_key=True)
    fecha = Column(DateTime, default=datetime.now)
    equipo_local_id = Column(Integer, ForeignKey('equipos.id'))
    equipo_visitante_id = Column(Integer, ForeignKey('equipos.id'))
    goles_local = Column(Integer, default=0)
    goles_visitante = Column(Integer, default=0)
    
    # Relaciones
    eventos = relationship("Evento", back_populates="partido")

class Evento(Base):
    __tablename__ = 'eventos'
    id = Column(Integer, primary_key=True)
    tipo = Column(String) # GOL, ASISTENCIA, AMARILLA
    minuto = Column(Integer)
    partido_id = Column(Integer, ForeignKey('partidos.id'))
    jugador_id = Column(Integer, ForeignKey('jugadores.id'))
    
    # Relaciones
    partido = relationship("Partido", back_populates="eventos")
    jugador = relationship("Jugador", back_populates="eventos")

# --- CONEXIÓN ---
# Esto creará el archivo 'caimaneros.db' en la carpeta principal
engine = create_engine('sqlite:///caimaneros.db', echo=False)

def init_db():
    """Crea las tablas en la base de datos si no existen"""
    Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)