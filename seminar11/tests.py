from unittest import TestCase

from repository import Repository
from service import Service, NoSuchEvidencesException


class RepoTests(TestCase):
    def setUp(self) -> None:
        self.test_file_name = "test_evidence.txt"
        self.repo = Repository(self.test_file_name)

    def tearDown(self) -> None:
        pass
        # with open(self.test_file_name, "w") as f:
        #     f.writelines([])

    def test_get_all(self):
        all_evidences = self.repo.get_all()
        assert len(all_evidences) == 4
        assert all_evidences[0].get_id() == 1


class ServiceTests(TestCase):
    def setUp(self) -> None:
        self.test_file_name = "test_evidence.txt"
        self.repo = Repository(self.test_file_name)
        self.service = Service(self.repo)

    def test_evidences_by_suspect_finds_3(self):
        evidences = self.service.get_evidences_by_suspect("mon")
        self.assertEqual(len(evidences), 3)
        # TODO test order
        for evidence in evidences:
            self.assertEqual(evidence.get_suspect(),"Simon Petrikov")

    def test_evidences_by_suspect_find_none(self):
        with self.assertRaises(NoSuchEvidencesException):
            self.service.get_evidences_by_suspect("somethingaaaaaa")

    def test_group_by_suspect(self):
        by_suspect = self.service.group_by_suspect()
        self.assertEqual(len(by_suspect),2)
        self.assertEqual(len(by_suspect['Simon Petrikov']),3)
        self.assertEqual(len(by_suspect['John Doe']),1)
        self.assertEqual(by_suspect.get("something"),None)

    def test_compute_verdicts(self):
        verdicts = self.service.compute_verdicts()
        self.assertEqual(len(verdicts), 2)
        self.assertEqual(verdicts[0].get_suspect(),"Simon Petrikov")
        self.assertEqual(verdicts[0].get_nr_days(),371)
        self.assertEqual(verdicts[0].get_verdict(),"innocent")
        self.assertEqual(verdicts[1].get_suspect(),"John Doe")
        self.assertEqual(verdicts[1].get_nr_days(),0)
        self.assertEqual(verdicts[1].get_verdict(),"innocent")


