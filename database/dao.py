from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.filiale import Filiale
from model.archi import Archi

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_bonifici():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id,codice_operazione,id_filiale_origine,id_filiale_destinazione,importo FROM bonifico"""
        try:
            cursor.execute(query)
            for row in cursor:
                bonifico = Bonifico(
                    id=row["id"],
                    codice_operazione=row["codice_operazione"],
                    id_filiale_origine=row["id_filiale_origine"],
                    id_filiale_destinazione=row["id_filiale_destinazione"],
                    importo=row["importo"]
                )
                result[bonifico.id] = bonifico
        except Exception as e:
            print(f"Errore durante la query get_bonfici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id,nome,provincia FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    nome=row["nome"],
                    provincia=row["provincia"],

                )
                result[filiale.id] =filiale.nome
        except Exception as e:
            print(f"Errore durante la query get_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_archi():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """select  id_filiale_origine,id_filiale_destinazione,avg(importo) as media from bonifico  group by id_filiale_origine, id_filiale_destinazione """
        try:
            cursor.execute(query)
            for row in cursor:
                arco = Archi(**row)
                result[(arco.id_filiale_origine,arco.id_filiale_destinazione)] =[arco.id_filiale_origine,arco.id_filiale_destinazione,arco.media]
        except Exception as e:
            print(f"Errore durante la query get_archi: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result





