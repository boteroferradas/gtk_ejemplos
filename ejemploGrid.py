import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw


class FiestaPrincipal(Adw.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.set_title("Exemplo Gtk.Grid")
        self.set_default_size(600, 400)

        contedor_raiz = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.set_content(contedor_raiz)

        barra_superior = Adw.HeaderBar()
        contedor_raiz.append(barra_superior)

        # Contenedor principal para tus widgets (ej. un Box o un Grid)
        grid = Gtk.Grid(row_spacing=12, column_spacing=12)
        grid.set_vexpand(True)
        contedor_raiz.append(grid)

        # Ejemplo de widgets
        # Forma rápida: (orientación, valor_mínimo, valor_máximo, incremento)
        slider = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0, 4, 1)
        slider.set_draw_value(True)
        grid.attach(slider, 0, 0,50,1)

        checkSliderActivo = Gtk.CheckButton(label="Activo")
        # checkSliderActivo.connect('clicked', self.on_checkActivo)
        grid.attach_next_to(checkSliderActivo, slider, Gtk.PositionType.RIGHT, 2, 2)

        listaNum = Gtk.DropDown.gtk_string_list_new(4,["1","2","3","4"])
        grid.attach_next_to(listaNum,slider, Gtk.PositionType.BOTTOM, 2, 3)




    def ao_premer_boton(self, boton):
        print("Botón premido!")


class MinhaAplicacion(Adw.Application):
    def __init__(self, **kwargs):
        super().__init__(application_id="org.exemplo.MinhaAplicacion", **kwargs)
        self.connect('activate', self.on_activate)

    def on_activate(self, app):
        self.fiestra = FiestaPrincipal(application=app)
        self.fiestra.present()


if __name__ == '__main__':
    app = MinhaAplicacion()
    sys.exit(app.run(sys.argv))