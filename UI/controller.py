import flet as ft

from model import model
from model.model import Model

from database.DAO import DAO
model=Model()

class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model




    def handleAnalizza(self, e):
        self._view.txt_result.controls.clear()
        name = self._view.txt_name.value
        if name is None or name == "":
            self._view.create_alert("inserire un numero minimo")
            return
        try: name=int(name)
        except ValueError:
            self._view.create_alert("solo valori numerici accettati")
            return
        #costruzione grafo
        self._model.buildGraphPesato(name)
        self.loadFermate(self._view._ddAP)
        self.loadFermate(self._view._ddAA)

        self._view.txt_result.controls.append(ft.Text(f"aereoporti con {name} compagnie: "))
        self._view.txt_result.controls.append(ft.Text(f"creato grafico ha {self._model.getNumNodi()} nodi"))
        self._view.txt_result.controls.append(ft.Text(f"creato grafico ha {self._model.getNumArchi()} archi"))
        aereoporti = self._model.getNodes()
        for a in aereoporti:
            self._view.txt_result.controls.append(ft.Text(f"{a}"))
            self._view.update_page()
        self._view.update_page()


    def loadFermate(self, dd: ft.Dropdown()):
        aereoporti = self._model.getNodes()

        if dd.label == "Aeroporto di Partenza":
            for a in aereoporti:
                dd.options.append(ft.dropdown.Option(text=a.IATA_CODE,
                                                     data=a,
                                                     on_click=self.read_DD_Partenza))
        elif dd.label == "Aeroporto di Arrivo":
            for a in aereoporti:
                dd.options.append(ft.dropdown.Option(text=a.IATA_CODE,
                                                     data=a,
                                                     on_click=self.read_DD_Arrivo))


    def read_DD_Partenza(self,e):
        print("read_DD_Partenza called ")
        if e.control.data is None:
            self._fermataPartenza = None
        else:
            self._fermataPartenza = e.control.data

    def read_DD_Arrivo(self,e):
        print("read_DD_Arrivo called ")
        if e.control.data is None:
            self._fermataArrivo = None
        else:
            self._fermataArrivo = e.control.data

    def handleTestConnessione(self):
        pass

