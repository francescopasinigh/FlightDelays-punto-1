from database.DB_connect import DBConnect
from model.airport import Airport
from model.tratta import Tratta


class DAO():

    @staticmethod
    def getAllAirports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

        self.areoporti = DAO.getAllAirports()

    @staticmethod
    def getAllAirportsPesati(n, idMapA):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select a.ID, a.AIRPORT ,count(distinct f.AIRLINE_ID) as peso
                    from airlines as al, airports as a , flights as f 
                    where al.ID=f.AIRLINE_ID
                    and a.ID=ORIGIN_AIRPORT_ID or a.ID=f.DESTINATION_AIRPORT_ID
                    group by a.ID 
                     having peso>=%s order by peso asc"""

        cursor.execute(query,(n,))

        for row in cursor:
            result.append(idMapA[row["ID"]])

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdgesv1(idMapA):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID ,count(*) as peso
                    from flights f 
                    group by f.ORIGIN_AIRPORT_ID , f.DESTINATION_AIRPORT_ID """

        cursor.execute(query)

        for row in cursor:
            result.append((Tratta(
                idMapA[row["ORIGIN_AIRPORT_ID"]],
                idMapA[row["DESTINATION_AIRPORT_ID"]],
                row["peso"])))

        cursor.close()
        conn.close()
        return result