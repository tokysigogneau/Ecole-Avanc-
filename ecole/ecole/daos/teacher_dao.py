from models.teacher import Teacher
from daos.dao import Dao
from dataclasses import dataclass
from typing import Optional




@dataclass
class TeacherDao(Dao[Teacher]):

    def create(self, teacher: Teacher) -> int:
        """Crée en BD l'entité Address correspondant au cours address

        :param address: à créer sous forme d'entité Address en BD
        :return: l'id de l'entité insérée en BD (0 si la création a échoué)
        """
        ...
        return 0

    def read (self, id_teacher) -> Optional[Teacher]:

        teacher: Optional[Teacher]

        with Dao.connection.cursor() as cursor:
            sql = "SELECT first_name,last_name, age, hiring_date FROM `teacher` INNER JOIN person on teacher.id_person = person.id_person WHERE id_teacher=%s "



            cursor.execute(sql, (id_teacher,))
            record = cursor.fetchone()
        if record is not None:
            teacher = Teacher( record['first_name'],record['last_name'], record['age'], record['hiring_date'])
            # teacher.id = record['id_teacher']
        else:
            teacher = None

        return teacher

    def update(self, teacher: Teacher) -> bool:
        """Met à jour en BD l'entité Address correspondant à address, pour y correspondre

        :param address: cours déjà mis à jour en mémoire
        :return: True si la mise à jour a pu être réalisée
        """
        ...
        return True

    def delete(self, teacher: Teacher) -> bool:
        """Supprime en BD l'entité Address correspondant à address

        :param address: cours dont l'entité Address correspondante est à supprimer
        :return: True si la suppression a pu être réalisée
        """
        ...
        return True