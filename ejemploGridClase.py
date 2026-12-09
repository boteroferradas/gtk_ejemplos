import sys
import gi

gi.require_version('Gtk', '4.0')
from gi.repository import Gtk


class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__(self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("Exemplo Gtk.Stack con Grid e Controis")
        self.set_default_size(400, 200)

        # --- Controis da primeira páxina (Grid) ---
        self.sclEscala = Gtk.Scale()
        self.sclEscala.set_sensitive(False)
        self.sclEscala.set_range(1, 4)
        self.sclEscala.add_mark(1, Gtk.PositionType.TOP)
        self.sclEscala.add_mark(2, Gtk.PositionType.TOP)
        self.sclEscala.add_mark(3, Gtk.PositionType.TOP)
        self.sclEscala.add_mark(4, Gtk.PositionType.TOP)
        self.sclEscala.set_size_request(100, 10)
        self.sclEscala.set_increments(1, 4)
        self.sclEscala.connect('change-value', self.on_sclEscala_change_value)

        self.chkEscala = Gtk.CheckButton(label="Activado")
        self.chkEscala.connect('toggled', self.on_chkEscala_toggled)

        self.cmbValores = Gtk.ComboBoxText()
        self.cmbValores.set_sensitive(False)
        self.cmbValores.append_text('1')
        self.cmbValores.append_text('2')
        self.cmbValores.append_text('3')
        self.cmbValores.append_text('4')
        self.cmbValores.connect('changed', self.on_cmbValores_changed)

        self.chkCombo = Gtk.CheckButton(label="Activado")
        self.chkCombo.connect('toggled', self.on_chkCombo_toggled)

        self.lbrBarra = Gtk.LevelBar()
        self.lbrBarra.set_min_value(1)
        self.lbrBarra.set_max_value(4)

        # Caixa lateral (caixaRbt) que aparecía referenciada no Grid
        caixaRbt = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        rbt1 = Gtk.CheckButton(label="Opción 1")
        rbt2 = Gtk.CheckButton(label="Opción 2", group=rbt1)
        rbt3 = Gtk.CheckButton(label="Opción 3", group=rbt1)
        caixaRbt.append(rbt1)
        caixaRbt.append(rbt2)
        caixaRbt.append(rbt3)

        # --- Disposición en maia (Gtk.Grid) ---
        maia = Gtk.Grid(column_spacing=10, row_spacing=10, margin_top=10, margin_bottom=10, margin_start=10, margin_end=10)
        maia.attach(self.sclEscala, 1, 1, 1, 1)
        maia.attach_next_to(self.chkEscala, self.sclEscala, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(caixaRbt, self.chkEscala, Gtk.PositionType.RIGHT, 1, 3)
        maia.attach_next_to(self.cmbValores, self.sclEscala, Gtk.PositionType.BOTTOM, 1, 1)
        maia.attach_next_to(self.chkCombo, self.cmbValores, Gtk.PositionType.RIGHT, 1, 1)
        maia.attach_next_to(self.lbrBarra, self.cmbValores, Gtk.PositionType.BOTTOM, 1, 1)

        # --- Configuración do Stack e das páxinas ---
        pila = Gtk.Stack()
        pila.set_transition_type(Gtk.StackTransitionType.SLIDE_LEFT_RIGHT)
        pila.set_transition_duration(500)

        # Páxina 1: A maia cos controis
        pila.add_titled(maia, "caixa1", "Caixa1 con etiqueta")

        # Páxina 2: Unha caixa cunha etiqueta
        paxina2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, margin_top=10, margin_start=10)
        paxina2.append(Gtk.Label(label="Páxina con imaxe como título"))
        pila.add_titled(paxina2, "caixa2", "Caixa2, case igual que a anterior")

        # Selector de páxinas (StackSwitcher)
        selector_pila = Gtk.StackSwitcher()
        selector_pila.set_stack(pila)

        # Contedor principal vertical
        caixaV = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        caixaV.append(selector_pila)
        caixaV.append(pila)

        self.set_child(caixaV)

    # --- Manejadores de sinais (Callbacks) ---
    def on_chkEscala_toggled(self, button):
        self.sclEscala.set_sensitive(button.get_active())

    def on_chkCombo_toggled(self, button):
        self.cmbValores.set_sensitive(button.get_active())

    def on_sclEscala_change_value(self, scale, scroll, value):
        self.lbrBarra.set_value(value)

    def on_cmbValores_changed(self, combo):
        texto = combo.get_active_text()
        if texto is not None:
            self.lbrBarra.set_value(float(texto))


class Aplicacion(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="org.exemplo.StackLayout")

    def do_activate(self):
        win = FiestraPrincipal(application=self)
        win.present()


if __name__ == "__main__":
    app = Aplicacion()
    app.run(sys.argv)