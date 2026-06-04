#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('WebKit2', '4.0')
from gi.repository import Gtk, WebKit2

class DummyBrowser(Gtk.Window):
    def __init__(self):
        super().__init__(title='DummyOS Browser')
        self.set_default_size(1100, 720)
        self.set_border_width(12)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.add(vbox)

        toolbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        self.url_entry = Gtk.Entry()
        self.url_entry.set_text('https://example.com')
        self.url_entry.connect('activate', self.on_go_clicked)

        go_button = Gtk.Button(label='Go')
        go_button.connect('clicked', self.on_go_clicked)

        toolbar.pack_start(self.url_entry, True, True, 0)
        toolbar.pack_start(go_button, False, False, 0)
        vbox.pack_start(toolbar, False, False, 0)

        self.webview = WebKit2.WebView()
        self.webview.load_uri(self.url_entry.get_text())

        scroll = Gtk.ScrolledWindow()
        scroll.add(self.webview)
        vbox.pack_start(scroll, True, True, 0)

    def on_go_clicked(self, widget):
        uri = self.url_entry.get_text().strip()
        if not uri.startswith('http'):
            uri = 'https://' + uri
        self.webview.load_uri(uri)

if __name__ == '__main__':
    window = DummyBrowser()
    window.connect('destroy', Gtk.main_quit)
    window.show_all()
    Gtk.main()
