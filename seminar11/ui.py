from service import Service, NoSuchEvidencesException


class Ui:
    def __init__(self, service):
        self.__service:Service = service

    def menu(self):
        print("1 - Filter by suspect")
        print("2 - Find criminals")
        print("0 - exit")

    def filter_by_suspect(self):
        suspect = input("Enter suspect:")
        try:
            evidences = self.__service.get_evidences_by_suspect(suspect)
            for evidence in evidences:
                print(evidence)
        except NoSuchEvidencesException:
            print("No such evidences")

    def find_criminals(self):
        verdicts = self.__service.compute_verdicts()
        for verdict in verdicts:
            print(verdict)

    def run(self):
        while True:
            try:
                self.menu()
                command = input("Enter option: ")
                match command:
                    case "1":
                        self.filter_by_suspect()

                    case "2":
                        self.find_criminals()
                    case "0":
                        print("Bye")
                        break

                    case _:
                        print("Invalid command")

            except Exception as e:
                print(e)


