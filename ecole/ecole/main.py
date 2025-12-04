#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Application de gestion d'une école
"""

from business.school import School


def main() -> None:
    """Programme principal."""
    print("""\
--------------------------
Bienvenue dans notre école
--------------------------""")

    school: School = School()

    # initialisation d'un ensemble de cours, enseignants et élèves composant l'école
    school.init_static()

    # affichage de la liste des cours, leur enseignant et leurs élèves
    school.display_courses_list()




    print(school.get_course_by_id(1))
    print(school.get_course_by_id(2))
    print(school.get_course_by_id(9))
    print()



    print('//////////////////// DEBUT EXERCICE ////////////////')
    print("Liste des étudiants + leurs addresse : ")
    print(school.get_student_by_id(1))
    print(school.get_address_by_id(1))
    print()

    print(school.get_student_by_id(2))
    print(school.get_address_by_id(2))
    print()

    print(school.get_student_by_id(3))
    print(school.get_address_by_id(3))
    print()

    print("Liste des Teacher : ")
    print(school.get_teacher_by_id(1))
    print(school.get_teacher_by_id(2))
    print(school.get_teacher_by_id(3))
    print(school.get_teacher_by_id(4))
    print(school.get_teacher_by_id(5))
    print(school.get_teacher_by_id(6))
    print()


if __name__ == '__main__':
    main()
