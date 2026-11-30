
from dataclasses import dataclass


@dataclass
class Archi:

    id_filiale_origine: int
    id_filiale_destinazione: int
    media: float




    def __eq__(self, other):
        return isinstance(other, Archi) and self.id == other.id

    def __str__(self):
        return f"{self.id_filiale_origine} ,{self.id_filiale_destinazione} ,media: {self.media}"

    def __repr__(self):
        return f"{self.id_filiale_origine},{self.id_filiale_destinazione}"