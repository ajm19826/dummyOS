#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class DummyNotepad(Gtk.Window):
    def __init__(self):
        super().__init__(title='DummyOS Notepad')
        self.set_default_size(900, 680)
        self.set_border_width(10)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.add(vbox)

        toolbar = Gtk.Box(orientation=Gtk.Orientation_HORIZONTAL, spacing=6)
        open_button = Gtk.Button(label='Open')
        open_button.connect('clicked', self.on_open)
        save_button = Gtk.Button(label='Save')
        save_button.connect('clicked', self.on_save)

        toolbar.pack_start(open_button, False, False, 0)
        toolbar.pack_start(save_button, False, False, 0)
        vbox.pack_start(toolbar, False, False, 0)

        self.text_view = Gtk.TextView()
        self.text_view.set_wrap_mode(Gtk.WrapMode.WORD)
        scroll = Gtk.ScrolledWindow()
        scroll.add(self.text_view)
        vbox.pack_start(scroll, True, True, 0)

    def on_open(self, button):
        dialog = Gtk.FileChooserDialog(title='Open text file', parent=self, action=Gtk.FileChooserAction.OPEN)
        dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_OPEN, Gtk.ResponseType.OK)
        dialog.set_current_folder('/tmp')
        if dialog.run() == Gtk.ResponseType.OK:
            path = dialog.get_filename()
            with open(path, 'r', encoding='utf-8', errors='ignore') as handle:
                buffer = self.text_view.get_buffer()
                buffer.set_text(handle.read())
        dialog.destroy()

    def on_save(self, button):
        dialog = Gtk.FileChooserDialog(title='Save text file', parent=self, action=Gtk.FileChooserAction.SAVE)
        dialog.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_SAVE, Gtk.ResponseType.OK)
        dialog.set_current_folder('/tmp')
        dialog.set_current_name('note.txt')
        if dialog.run() == Gtk.ResponseType.OK:
            path = dialog.get_filename()
            buffer = self.text_view.get_buffer()
            start, end = buffer.get_bounds()
            with open(path, 'w', encoding='utf-8') as handle:
                handle.write(buffer.get_text(start, end, True))
        dialog.destroy()

if __name__ == '__main__':
    app = DummyNotepad()
    app.connect('destroy', Gtk.main_quit)
    app.show_all()
    Gtk.main()
