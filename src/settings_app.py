#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

import configparser
import os

CONFIG_PATH = '/etc/dummyos/settings.conf'

class SettingsApp(Gtk.Window):
    def __init__(self):
        super().__init__(title='DummyOS Settings')
        self.set_default_size(640, 420)
        self.set_border_width(12)

        self.config = configparser.ConfigParser()
        self.load_settings()

        grid = Gtk.Grid(column_spacing=12, row_spacing=12)
        self.add(grid)

        wallpaper_label = Gtk.Label(label='Wallpaper style:')
        wallpaper_label.set_halign(Gtk.Align.START)
        grid.attach(wallpaper_label, 0, 0, 1, 1)

        self.wallpaper_combo = Gtk.ComboBoxText()
        self.wallpaper_combo.append_text('Red/Black Checkerboard')
        self.wallpaper_combo.append_text('Solid Teal (Lite Mode)')
        self.wallpaper_combo.set_active(0 if self.config.getboolean('appearance', 'lite_mode', fallback=False) else 0)
        grid.attach(self.wallpaper_combo, 1, 0, 2, 1)

        self.lite_mode_switch = Gtk.Switch()
        self.lite_mode_switch.set_active(self.config.getboolean('appearance', 'lite_mode', fallback=False))
        self.lite_mode_switch.connect('state-set', self.on_lite_mode_toggle)

        lite_label = Gtk.Label(label='Lite Mode')
        lite_label.set_halign(Gtk.Align.START)
        grid.attach(lite_label, 0, 1, 1, 1)
        grid.attach(self.lite_mode_switch, 1, 1, 1, 1)

        self.status_label = Gtk.Label(label='Changes require reboot to apply.')
        self.status_label.set_line_wrap(True)
        grid.attach(self.status_label, 0, 2, 3, 1)

        save_button = Gtk.Button(label='Save Settings')
        save_button.connect('clicked', self.on_save)
        grid.attach(save_button, 0, 3, 3, 1)

    def load_settings(self):
        if os.path.exists(CONFIG_PATH):
            self.config.read(CONFIG_PATH)
        else:
            self.config['appearance'] = {'lite_mode': 'false'}

    def on_lite_mode_toggle(self, switch, state):
        self.config['appearance']['lite_mode'] = str(state).lower()
        self.status_label.set_text('Lite Mode toggled. Save and reboot to apply.')
        return False

    def on_save(self, button):
        if not os.path.exists('/etc/dummyos'):
            os.makedirs('/etc/dummyos', exist_ok=True)
        with open(CONFIG_PATH, 'w') as handle:
            self.config.write(handle)
        self.status_label.set_text('Settings saved. Reboot is required for full effect.')
        self.show_message('Settings saved successfully.', Gtk.MessageType.INFO)

    def show_message(self, text, message_type):
        dialog = Gtk.MessageDialog(parent=self, flags=0, message_type=message_type, buttons=Gtk.ButtonsType.OK, text=text)
        dialog.run()
        dialog.destroy()

if __name__ == '__main__':
    win = SettingsApp()
    win.connect('destroy', Gtk.main_quit)
    win.show_all()
    Gtk.main()
