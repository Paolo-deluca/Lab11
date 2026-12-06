from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni_collegate(anno):

        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT s.*
                        FROM stazione s, tratta t 
                        WHERE (s.id = t.id_stazione1 or s.id = id_stazione2) AND t.anno <= %s
                        """
            cursor.execute(query,(anno,))
            result = []
            for r in cursor:
                a = Stazione(**r)
                result.append(a)
        finally:
            cursor.close()
            cnx.close()
        return result
    @staticmethod
    def get_tratte(anno): #nell'arco puoi prendere tutto tenendo i duplicati, tanto poi li leva la funzione stessa
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = query = """SELECT *
           FROM tratta
           WHERE anno <= %s"""
            cursor.execute(query,(anno,))
            result = []
            for r in cursor:
                a = Tratta(**r)
                result.append(a)
        finally:
            cursor.close()
            cnx.close()
        return result

if __name__ == '__main__':
    DAO.get_stazioni_collegate(2000)


