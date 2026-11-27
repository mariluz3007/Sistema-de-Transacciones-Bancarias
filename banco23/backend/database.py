import sqlite3
from pathlib import Path

db_banco = Path(__file__).resolve().parent / "banco.db"

def conexion():
    conex = sqlite3.connect(db_banco)
    conex.row_factory = sqlite3.Row 
    return conex 

def tablas_db():
    with conexion() as conex:
        conex.execute("""
            create table if not exists Cliente (
                Id integer primary key autoincrement,
                Nombre text,
                Cedula text
                )
        """) 

        #---------------------------------------------------

        conex.execute("""
            create table if not exists Deposito (
                Id integer primary key autoincrement,
                ClienteId integer,
                Monto real,
                Fecha text
                )
        """) 

        #---------------------------------------------------

        conex.execute("""
            create table if not exists Retiro (
                Id integer primary key autoincrement,
                ClienteId integer,
                Monto real,
                Fecha text
                )
        """) 

def balance(cliente_id):
    with conexion() as conex:
        depositos = conex.execute("""
            SELECT COALESCE(SUM(Monto), 0)
            FROM Deposito
            WHERE ClienteId = ?
        """, (cliente_id,)).fetchone()[0]


#-------------------------------------------------

        retiros = conex.execute("""
                    SELECT COALESCE(SUM(Monto), 0)
                    FROM Retiro
                    WHERE ClienteId = ?
                """, (cliente_id,)).fetchone()[0]
    return depositos - retiros
                