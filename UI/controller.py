import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        testo = self._view.importo_medio_minimo.value

        try:
            threshold = float(testo)
        except (ValueError, TypeError):
            self._view.show_alert("Inserisci un numero valido.")
            return

        num_archi,nodi,archi_validi= self._model.costruisci_grafo(threshold)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(f"numeri di nodi: {nodi}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"numeri di archi: {num_archi}"))
        for riga in archi_validi:
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{riga[0]} - {riga[1]} - {riga[2]}"))
        self._view.update()



