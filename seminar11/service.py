from datetime import datetime

from domain import Evidence, VerdictDTO
from repository import Repository


class NoSuchEvidencesException(Exception):
    pass


class Service:
    def __init__(self, repo):
        self.__repo: Repository = repo

    def get_evidences_by_suspect(self, suspect: str):
        all_evidences = self.__repo.get_all()
        result = []
        for evidence in all_evidences:
            if suspect in evidence.get_suspect():
                result.append(evidence)

        if not result:
            raise NoSuchEvidencesException
        result.sort(key=lambda e: e.get_date(), reverse=True)
        return result

    def group_by_suspect(self):
        """
        Group evidences by suspect
        :return: a dictionary of shape {suspect: [list of evidences]}
        """
        by_suspect = {}
        for evidence in self.__repo.get_all():
            suspect = evidence.get_suspect()
            if suspect not in by_suspect:
                by_suspect[suspect] = []
            by_suspect[suspect].append(evidence)
        return by_suspect

    def compute_verdicts(self):
        by_suspect = self.group_by_suspect()
        result = []
        for suspect, evidences in by_suspect.items():
            distinct_types = set([e.get_evidence_type() for e in evidences])
            verdict = "innocent" if len(distinct_types)<3 else "criminal"
            dates:list[datetime] = [e.get_date() for e in evidences]
            first = min(dates)
            last = max(dates)
            days_diff = last - first
            result.append(VerdictDTO(suspect=suspect, nr_days=days_diff.days, nr_evidences=len(distinct_types), verdict=verdict))

        return result
