import toga
from toga.style.pack import COLUMN, Pack
from landgo.db.manager import DatabaseManager
from landgo.screens.home_screen import HomeScreen
from landgo.screens.alphabet_screen import AlphabetScreen
from landgo.screens.dictionary_screen import DictionaryScreen
from landgo.screens.test_screen import TestMenuScreen, TestScreen
from landgo.screens.stats_screen import StatsScreen


class LandGoApp(toga.App):

    def startup(self):
        # Вместо self.paths.data подключаемся напрямую к ресурсам приложения
        db_path = str(self.paths.app / "resources" / "landgo.db")
        
        self.db = DatabaseManager.get_instance(db_path)
        self.db.connect()
        
        self.main_window = toga.MainWindow(title="LandGo", size=(400, 700))
        self.show_home()
        self.main_window.show()

    def _set(self, w):
        self.main_window.content = w

    def show_home(self):       self._set(HomeScreen(self).build())
    def show_alphabet(self):   self._set(AlphabetScreen(self).build())
    def show_dictionary(self): self._set(DictionaryScreen(self).build())
    def show_test_menu(self):  self._set(TestMenuScreen(self).build())
    def show_stats(self):      self._set(StatsScreen(self).build())

    def show_test(self, tid, tname):
        self._set(TestScreen(self, tid, tname).build())


def main():
    return LandGoApp("LandGo", "ru.dstu.landgo")
