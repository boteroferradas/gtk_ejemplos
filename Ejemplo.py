import sys
import gi

gi.require_version('Gtk', '3.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw

class FiestaPrincipal(Gtk.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

class MinhaAplicacion(Gtk.Application):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.connect('activate', self.on_activate)

    def on_activate(self, app):
        self.fiestra = FiestaPrincipal(application = app)
        self.fiestra.present()

if __name__ == '__main__':
    app = MinhaAplicacion()