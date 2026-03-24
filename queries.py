class Queries(object):
    """
    TP4 student template.

    Each method must return a SQL query string compatible with DuckDB.
    The autograder discovers which methods are required via:
    - autograder/tests/test_cases.json (student_function field)
    """

    def __init__(self):
        pass

    def query_1(self):
        query = """
        SELECT DISTINCT idclient
        FROM Reservation
        WHERE prixtotal > 100;
        """
        return query

    def query_2(self):

        query = """
        SELECT r.idclient
        FROM Reservation r, Item i, Vehicule v
        WHERE r.iditem = i.iditem
        AND i.iditem = v.iditem
        GROUP BY r.idclient
        HAVING SUM(r.prixtotal) > 1670;
        """
        return query

    def query_3(self):

        query = """
        SELECT idutilisateur
        FROM Utilisateur
        WHERE idutilisateur NOT IN (
            SELECT r.idclient
            FROM Reservation r, Utilisateur f
            WHERE r.idfournisseur = f.idutilisateur
            AND f.email = 'fournisseur@gmail.com'
        );
        """
        return query

    def query_4(self):

        query = """
        SELECT a.numero, a.appartement, a.ville, a.province, a.pays, a.codepostal, i.prix
        FROM Espace e, Item i, Adresseitem a
        WHERE e.iditem = i.iditem
        AND e.iditem = a.iditem
        AND e.largeur = 3
        AND e.longeur = 5
        AND e.hauteur = 3;
        """
        return query

    def query_5(self):

        query = """
        SELECT DISTINCT u.nom, u.prenom
        FROM Reservation r, Utilisateur u, Utilisateur f, Item i, Vehicule v
        WHERE r.idclient = u.idutilisateur
        AND r.idfournisseur = f.idutilisateur
        AND r.iditem = i.iditem
        AND i.iditem = v.iditem
        AND f.prenom = 'Sam'
        AND f.nom = 'Kol';
        """
        return query

    def query_6(self):

        query = """
        SELECT COUNT(DISTINCT r.idclient)
        FROM Reservation r, Utilisateur u
        WHERE r.idclient = u.idutilisateur
        AND u.villeutilis IS NULL;
        """
        return query

    def query_7(self):

        query = """
        SELECT DISTINCT u.nom, u.prenom
        FROM Reservation r, Utilisateur u
        WHERE r.idfournisseur = u.idutilisateur
        AND r.prixtotal > ALL (
            SELECT r2.prixtotal
            FROM Reservation r2, Utilisateur f
            WHERE r2.idfournisseur = f.idutilisateur
            AND f.prenom = 'Lionel'
            AND f.nom = 'Talon'
        );
        """
        return query

    def query_8(self):

        query = """
        SELECT idutilisateur
        FROM Utilisateur
        WHERE NOT EXISTS (
            SELECT idfournisseur
            FROM Reservation
            EXCEPT
            SELECT r.idfournisseur
            FROM Reservation r
            WHERE r.idclient = idutilisateur
        );
        """
        return query

    def query_9(self):
        query = """

        """
        return query

    def query_10(self):
        query = """

        """
        return query

    def query_11(self):
        query = """

        """
        return query

    def query_12(self):
        query = """

        """
        return query

    def query_13(self):
        query = """

        """
        return query

    def query_14(self):
        query = """

        """
        return query

    def query_15(self):
        query = """

        """
        return query

    def query_16(self):
        query = """

        """
        return query