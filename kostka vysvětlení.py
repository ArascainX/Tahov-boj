class Kostka:
    """
      Třída reprezentuje hrací kostku.
      """

    def __init__(self, pocet_sten=6):        #=6 je výchozí hodnota , když není zadána žádná
        self._pocet_sten = pocet_sten      # jedno podtržítko dává najevo, že nechceme, aby se k atributu přistupovalo přímo(neveřejný)

    def vrat_pocet_sten(self):
        """
        Vrátí počet stěn kostky.
        """
        return self._pocet_sten

    def hod(self):
        """
        Vykoná hod kostkou a vrátí číslo od 1 do
        počtu stěn.
        """
        import random as _random
        return _random.randint(1, self._pocet_sten)

    def __str__(self):
        """
        Vrací textovou reprezentaci kostky.
        """
        return str(f"Kostka s {self._pocet_sten} stěnami")
