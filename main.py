from arena import Arena
from kostka import Kostka
from bojovnik import Bojovnik
from mag import Mag

kostka = Kostka(6)
garen = Bojovnik("Garen", 100, 20, 15, kostka)
gandalf = Mag("Gandalf", 100, 15, 10, kostka, 30, 45)
arena = Arena(garen, gandalf, kostka)
arena.zapas()


