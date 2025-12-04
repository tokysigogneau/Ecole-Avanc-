from models.student import Student
from models.address import Address
from daos.dao import Dao
from dataclasses import dataclass
from typing import Optional




@dataclass
class StudentDao(Dao[Student]):

    def create(self, address: Address) -> int:
        """Crée en BD l'entité Address correspondant au cours address

        :param address: à créer sous forme d'entité Address en BD
        :return: l'id de l'entité insérée en BD (0 si la création a échoué)
        """
        ...
        return 0

    def read (self, id_student) -> Optional[Student]:

        student: Optional[Student]

        with Dao.connection.cursor() as cursor:
            sql = "SELECT first_name,last_name, age, student_nbr FROM `student` INNER JOIN person on student.fk_id_person = person.id_person WHERE id_person=%s "



            cursor.execute(sql, (id_student,))
            record = cursor.fetchone()
        if record is not None:
            student = Student( record['first_name'],record['last_name'], record['age'])

        else:
            student = None

        return student

    def update(self, address: Address) -> bool:
        """Met à jour en BD l'entité Address correspondant à address, pour y correspondre

        :param address: cours déjà mis à jour en mémoire
        :return: True si la mise à jour a pu être réalisée
        """
        ...
        return True

    def delete(self, address: Address) -> bool:
        """Supprime en BD l'entité Address correspondant à address

        :param address: cours dont l'entité Address correspondante est à supprimer
        :return: True si la suppression a pu être réalisée
        """
        ...
        return True