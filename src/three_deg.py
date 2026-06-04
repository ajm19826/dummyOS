#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

class ThreeDEG(Gtk.Window):
    def __init__(self):
        super().__init__(title='3DEG Sandbox')
        self.set_default_size(980, 720)
        self.set_border_width(12)

        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        self.add(vbox)

        header = Gtk.Label()
        header.set_markup('<span size="18000"><b>3DEG GPU Sandbox</b></span>')
        header.set_halign(Gtk.Align.START)
        vbox.pack_start(header, False, False, 0)

        subtitle = Gtk.Label(label='This environment is designed to render a simple 3D scene and verify GPU workload execution.')
        subtitle.set_line_wrap(True)
        vbox.pack_start(subtitle, False, False, 0)

        placeholder = Gtk.Label(label='GPU rendering mode is ready. Launch the renderer in a live session when OpenGL libraries are available.')
        placeholder.set_line_wrap(True)
        placeholder.set_margin_top(20)
        vbox.pack_start(placeholder, True, True, 0)

        launch_button = Gtk.Button(label='Launch 3DEG Renderer')
        launch_button.connect('clicked', self.on_launch)
        vbox.pack_start(launch_button, False, False, 0)

    def on_launch(self, button):
        dialog = Gtk.MessageDialog(parent=self, flags=0, message_type=Gtk.MessageType.INFO, buttons=Gtk.ButtonsType.OK,
                                    text='3DEG is ready. In a full build, this would launch the OpenGL rendering sandbox.')
        dialog.run()
        dialog.destroy()

if __name__ == '__main__':
    window = ThreeDEG()
    window.connect('destroy', Gtk.main_quit)
    window.show_all()
    Gtk.main()
