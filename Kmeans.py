from random import randint
import Python.clusteringEquations as cE

class Kmeans:

    def __init__(self, dataset):
        self.dataset = dataset
        pass

    def algorithm(self, k):
        c = []
        for i in k:
            c.append(self.dataset[randint(0,len(self.dataset))])
        while True:
            self.__assignment(c,k)
            self.__refit()
        
    def __assignment(c,k):
        for i in k:
            
            break
        pass

    def __refit():
        pass

