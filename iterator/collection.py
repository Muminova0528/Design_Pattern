from abc import ABC, abstractmethod


class Collection(ABC):

    @abstractmethod
    def getIterator(self):
        pass