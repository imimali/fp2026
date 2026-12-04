class Evidence:
    def __init__(self, e_id, description, date, evidence_type, suspect):
        """
        Create a new evidence
        :param e_id: id of evidence
        :param description: description, string
        :param date: of type datetime
        :param evidence_type: asdgjoas
        :param suspect:
        """
        self.__id = e_id
        self.__description = description
        self.__date = date
        self.__evidence_type = evidence_type
        self.__suspect = suspect

    def get_id(self):
        return self.__id

    def get_description(self):
        return self.__description

    def get_date(self):
        return self.__date

    def get_evidence_type(self):
        return self.__evidence_type

    def get_suspect(self):
        return self.__suspect


    def __str__(self) -> str:
        return f"Evidence({self.get_id()},{self.get_description()},{self.get_date()},{self.get_evidence_type()},{self.get_suspect()})"


class VerdictDTO:
    def __init__(self, suspect, nr_evidences, nr_days, verdict):
        self.__suspect = suspect
        self.__nr_evidences = nr_evidences
        self.__nr_days = nr_days
        self.__verdict = verdict

    def __str__(self) -> str:
        return f"{self.__suspect}: {self.__nr_evidences}, {self.__nr_days}, {self.__verdict}"

    def get_suspect(self):
        return self.__suspect

    def get_nr_evidences(self):
        return self.__nr_evidences
    def get_nr_days(self):
        return self.__nr_days

    def get_verdict(self):
        return self.__verdict