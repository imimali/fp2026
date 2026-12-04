from repository import Repository
from service import Service
from ui import Ui

if __name__ == '__main__':
    repo = Repository("evidences.txt")
    service = Service(repo)
    ui = Ui(service)
    ui.run()