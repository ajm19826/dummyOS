#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class DummyCalculator(Gtk.Window):
    def __init__(self):
        super().__init__(title='DummyOS Calculator')
        self.set_default_size(320, 460)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        self.add(vbox)

        self.display = Gtk.Entry()
        self.display.set_editable(False)
        self.display.set_alignment(1)
        vbox.pack_start(self.display, False, False, 0)

        grid = Gtk.Grid(column_spacing=6, row_spacing=6)
        vbox.pack_start(grid, True, True, 0)

        buttons = [
            ('7', 0, 0), ('8', 1, 0), ('9', 2, 0), ('/', 3, 0),
            ('4', 0, 1), ('5', 1, 1), ('6', 2, 1), ('*', 3, 1),
            ('1', 0, 2), ('2', 1, 2), ('3', 2, 2), ('-', 3, 2),
            ('0', 0, 3), ('.', 1, 3), ('=', 2, 3), ('+', 3, 3),
            ('C', 0, 4), ('(', 1, 4), (')', 2, 4), ('⌫', 3, 4),
        ]

        for label, col, row in buttons:
            button = Gtk.Button(label=label)
            button.connect('clicked', self.on_button_clicked)
            grid.attach(button, col, row, 1, 1)

    def on_button_clicked(self, button):
        label = button.get_label()
        current = self.display.get_text()
        if label == 'C':
            self.display.set_text('')
            return
        if label == '⌫':
            self.display.set_text(current[:-1])
            return
        if label == '=':
            self.evaluate()
            return
        self.display.set_text(current + label)

    def evaluate(self):
        expression = self.display.get_text()
        try:
            result = str(eval(expression, {'__builtins__': None}, {}))
            self.display.set_text(result)
        except Exception:
            self.display.set_text('Error')

if __name__ == '__main__':
    app = DummyCalculator()
    app.connect('destroy', Gtk.main_quit)
    app.show_all()
    Gtk.main()
