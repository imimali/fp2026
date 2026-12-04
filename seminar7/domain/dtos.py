class CatPreferenceDTO:
    def __init__(self, cat_id, cat_name, nr_foods):
        self.__cat_id = cat_id
        self.__cat_name = cat_name
        self.__nr_foods = nr_foods

    @property
    def cat_id(self):
        return self.__cat_id

    @property
    def cat_name(self):
        return self.__cat_name

    @property
    def nr_foods(self):
        return self.__nr_foods

    def __str__(self) -> str:
        return f"({self.cat_name}: {self.nr_foods})"
