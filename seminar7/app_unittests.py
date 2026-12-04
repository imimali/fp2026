import unittest
from seminar7.repository import BaseFileRepository, IDAlreadyExistsError
from seminar7.domain import Cat

class TestBaseFileRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = BaseFileRepository("C:\\Users\\imremali\\mig\\fp2026-seminar1\\seminar7\\test_cats.txt",Cat)
        self.repo.add(Cat(1, "aaaa", "tabby", 4500))
        self.repo.add(Cat(2, "bbbb", "tabby", 4500))

    def tearDown(self) -> None:
        self.repo.clear()
        # with open("C:\\Users\\imremali\\mig\\fp2026-seminar1\\seminar7\\test_cats.txt","w+") as f:
        #     f.writelines([])

    def testAddCat(self):
        "AAA"
        self.repo.add(Cat(3,"aaaa","tabby",4500))
        self.assertEqual(len(self.repo.get_all()),3)
        with self.assertRaises(IDAlreadyExistsError):
            self.repo.add(Cat(3, "aaaa", "tabby", 4500))

    def testCatFoodPreferences2(self):
        print('another test is running')