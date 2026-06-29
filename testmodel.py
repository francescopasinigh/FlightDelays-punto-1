
from model.model import Model

model=Model()
model.buildGraphPesato(5)
print("Num nodi:", model.getNumNodi())
print("Num archi:", model.getNumArchi())
