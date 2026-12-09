import sys
import gi

gi.require_version('Gtk', '4.0')
from gi.repository import Gtk


class FiestraPrincipal(Gtk.ApplicationWindow):
    def __init__(self, *args, **kargs):
        super().__init__(*args, **kargs)

        self.set_title("Exemplo Gtk.Stack con Grid e Controis")
        self.set_default_size(400, 200)


        proveedor_css = Gtk.CssProvider()
        css = """
            label.meu-fondo {
                background-color: #ffcc00;
                color: #0000000;
                padding: 8px;
                border-radius: 4px;
            }
        """
        proveedor_css.load_form_data(proveedor_css)

        caixaV = Gtk.Box(orientation =Gtk.Orientation.VERTICAL, spacing=10)

        self.lblEtiqueta = Gtk.Label(label="Escribe o teu nome")
        self.lblEtiqueta.set_markup('<span background="#ffcc00" foreground="#000000">Texto</span>')

        contexto = self.lblEtiqueta.get_style_context()
        contexto.add_class ("meu-fondo")
        contexto.add_provider (proveedor_css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)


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

        # 1. Corrixidos os valores numéricos (1, 2, 3, 4)
        self.valoresCombo = Gtk.ListStore(int, str)
        self.valoresCombo.append((1, "Un"))
        self.valoresCombo.append((2, "Dous"))
        self.valoresCombo.append((3, "Tres"))
        self.valoresCombo.append((4, "Catro"))

        self.cmbValores = Gtk.ComboBox()
        self.cmbValores.set_sensitive(False)
        celdatexto = Gtk.CellRendererText()
        self.cmbValores.pack_start(celdatexto, expand=True)
        self.cmbValores.add_attribute(celdatexto, "text", 1)
        self.cmbValores.set_model(self.valoresCombo)
        self.cmbValores.connect('changed', self.on_cmbValores_changed)

        modeloIconas = Gtk.ListStore(str, str)
        modeloIconas.append(('Novo', 'document-new'))
        modeloIconas.append(('Abrir', 'document-open'))
        modeloIconas.append(('Gardar', 'document-save'))

        self.cmbConIconas = Gtk.ComboBox()
        self.cmbConIconas.set_model(modeloIconas)
        celdaTexto = Gtk.CellRendererText()
        celdaGraficos = Gtk.CellRendererPixbuf()

        self.cmbConIconas.pack_start(celdaTexto, True)
        self.cmbConIconas.pack_start(celdaGraficos, False)

        self.cmbConIconas.add_attribute(celdaTexto, "text", 0)
        self.cmbConIconas.add_attribute(celdaGraficos, "icon-name", 1)

        self.chkCombo = Gtk.CheckButton(label="Activado")
        self.chkCombo.connect('toggled', self.on_chkCombo_toggled)

        self.lbrBarra = Gtk.LevelBar()
        self.lbrBarra.set_min_value(1)
        self.lbrBarra.set_max_value(4)
        self.lbrBarra.set_value(1)

        # 2. Catro RadioButtons (CheckButton agrupados) cos nomes usados nos métodos
        caixaRbt = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        self.rbtUn = Gtk.CheckButton(label="Un")
        self.rbtDous = Gtk.CheckButton(label="Dous", group=self.rbtUn)
        self.rbtTres = Gtk.CheckButton(label="Tres", group=self.rbtUn)
        self.rbtCatro = Gtk.CheckButton(label="Catro", group=self.rbtUn)

        self.rbtUn.connect('toggled', self.on_radioButton, 1)
        self.rbtDous.connect('toggled', self.on_radioButton, 2)
        self.rbtTres.connect('toggled', self.on_radioButton, 3)
        self.rbtCatro.connect('toggled', self.on_radioButton, 4)

        caixaRbt.append(self.rbtUn)
        caixaRbt.append(self.rbtDous)
        caixaRbt.append(self.rbtTres)
        caixaRbt.append(self.rbtCatro)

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

        pila.add_titled(maia, "caixa1", "Caixa1 con etiqueta")

        paxina2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, margin_top=10, margin_start=10)
        paxina2.append(Gtk.Label(label="Páxina con imaxe como título"))
        pila.add_titled(paxina2, "caixa2", "Caixa2, case igual que a anterior")

        selector_pila = Gtk.StackSwitcher()
        selector_pila.set_stack(pila)

        caixaV = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        caixaV.append(selector_pila)
        caixaV.append(pila)

        self.set_child(caixaV)

    def on_chkCombo_toggled(self, control):
        self.cmbValores.set_sensitive(self.chkCombo.get_active())

    def on_chkEscala_toggled(self, control):
        self.sclEscala.set_sensitive(self.chkEscala.get_active())

    def on_cmbValores_changed(self, combo):
        fila = self.cmbValores.get_active_iter()
        if fila is not None:  # 3. Comprobación para evitar erro se non hai selección
            valor_numerico = self.valoresCombo[fila][0]
            self.sclEscala.set_value(valor_numerico)
            self.lbrBarra.set_value(valor_numerico)
            self._activar_radio(valor_numerico)

    def on_radioButton(self, control, numero):
        if control.get_active():
            self.cmbValores.set_active(numero - 1)
            self.sclEscala.set_value(numero)
            self.lbrBarra.set_value(numero)

    def on_sclEscala_change_value(self, control, tipoScrol, valor):
        valor_int = max(1, min(4, round(valor)))  # Asegura que estea entre 1 e 4
        self._activar_radio(valor_int)
        self.cmbValores.set_active(valor_int - 1)
        self.lbrBarra.set_value(valor_int)

    def _activar_radio(self, numero):
        match numero:
            case 1:
                self.rbtUn.set_active(True)
            case 2:
                self.rbtDous.set_active(True)
            case 3:
                self.rbtTres.set_active(True)
            case 4:
                self.rbtCatro.set_active(True)

    def on_txtCadroTextoCombo_activate(self, cadroTexto, modelo):
        novoElemento = cadroTexto.get_text()



class Aplicacion(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="org.exemplo.StackLayout")

    def do_activate(self):
        win = FiestraPrincipal(application=self)
        win.present()


if __name__ == "__main__":
    app = Aplicacion()
    app.run(sys.argv)