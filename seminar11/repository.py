from domain import Evidence
from datetime import datetime
class RepoError(Exception):
    pass
class Repository:
    def __init__(self, file_name):
        self.__file_name = file_name
        self.__elements = {}
        self.__read_from_file()

    def __read_from_file(self):
        try:
            with open(self.__file_name, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    e_id, description, date, e_type, suspect = line.strip().split(',')
                    e_id = int(e_id)
                    year, month, day = date.split('/')
                    e_date = datetime(int(year), int(month), int(day))
                    self.__elements[e_id] = Evidence(e_id, description, e_date, e_type, suspect)

        except IOError:
            raise RepoError

    def get_all(self):
        return list(self.__elements.values())