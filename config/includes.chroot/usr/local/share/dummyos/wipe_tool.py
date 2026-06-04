#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

import json
import os
import subprocess
import time
from datetime import datetime

LOG_PATH = '/var/log/dummyos-wipe.log'
CONFIRM_TEXT = 'WIPE THIS OS'

class WipeTool(Gtk.Window):
    def __init__(self):
        super().__init__(title='Wipe This OS')
        self.set_default_size(700, 420)
        self.set_border_width(12)

        if os.geteuid() != 0:
            self.show_error('Wipe tool requires root privileges. Please run as root.')
            return

        grid = Gtk.Grid(column_spacing=12, row_spacing=12)
        self.add(grid)

        self.device_store = Gtk.ListStore(str, str, str)
        self.load_devices()

        device_label = Gtk.Label(label='Select disk to wipe:')
        device_label.set_halign(Gtk.Align.START)
        grid.attach(device_label, 0, 0, 1, 1)

        self.device_combo = Gtk.ComboBox.new_with_model(self.device_store)
        renderer = Gtk.CellRendererText()
        self.device_combo.pack_start(renderer, True)
        self.device_combo.add_attribute(renderer, 'text', 0)
        self.device_combo.connect('changed', self.on_device_selected)
        grid.attach(self.device_combo, 1, 0, 2, 1)

        self.device_info = Gtk.Label(label='No device selected.')
        self.device_info.set_line_wrap(True)
        grid.attach(self.device_info, 0, 1, 3, 1)

        confirm_label = Gtk.Label(label=f'Type "{CONFIRM_TEXT}" to confirm:')
        confirm_label.set_halign(Gtk.Align.START)
        grid.attach(confirm_label, 0, 2, 1, 1)

        self.confirm_entry = Gtk.Entry()
        grid.attach(self.confirm_entry, 1, 2, 2, 1)

        self.wipe_button = Gtk.Button(label='Securely Wipe Disk')
        self.wipe_button.connect('clicked', self.on_wipe_clicked)
        self.wipe_button.set_sensitive(False)
        grid.attach(self.wipe_button, 0, 3, 3, 1)

        self.status_label = Gtk.Label(label='Ready. Select a device to begin.')
        self.status_label.set_line_wrap(True)
        grid.attach(self.status_label, 0, 4, 3, 1)

    def load_devices(self):
        try:
            result = subprocess.run(['lsblk', '-J', '-o', 'NAME,SIZE,TYPE,MOUNTPOINT,MODEL'], capture_output=True, text=True, check=True)
            payload = json.loads(result.stdout)
            self.device_store.clear()
            for block in payload.get('blockdevices', []):
                if block.get('type') == 'disk':
                    name = block.get('name')
                    size = block.get('size')
                    model = block.get('model') or 'Unknown'
                    self.device_store.append([f'/dev/{name}', size, model])
        except Exception as exc:
            self.show_error(f'Unable to enumerate disks: {exc}')

    def on_device_selected(self, combo):
        tree_iter = combo.get_active_iter()
        if tree_iter is None:
            self.device_info.set_text('No device selected.')
            self.wipe_button.set_sensitive(False)
            return
        device = self.device_store[tree_iter][0]
        size = self.device_store[tree_iter][1]
        model = self.device_store[tree_iter][2]
        self.device_info.set_text(f'Selected device: {device} ({size}) {model}')
        self.wipe_button.set_sensitive(True)

    def on_wipe_clicked(self, button):
        phrase = self.confirm_entry.get_text().strip()
        if phrase != CONFIRM_TEXT:
            self.show_message('Confirmation text does not match. Wipe cancelled.', Gtk.MessageType.WARNING)
            return

        tree_iter = self.device_combo.get_active_iter()
        if tree_iter is None:
            self.show_message('No disk selected.', Gtk.MessageType.ERROR)
            return

        device = self.device_store[tree_iter][0]
        self.status_label.set_text(f'Preparing to wipe {device}. This may take several minutes.')
        button.set_sensitive(False)
        self.run_wipe(device)

    def run_wipe(self, device):
        timestamp = datetime.utcnow().isoformat() + 'Z'
        try:
            subprocess.run(['shred', '--verbose', '--iterations=1', '--zero', device], check=True)
            message = f'Successfully wiped {device}.'
            result = 'PASS'
        except Exception as exc:
            message = f'Wipe failed for {device}: {exc}'
            result = 'FAIL'
        self.log_operation(device, result, message)
        self.status_label.set_text(message)
        self.wipe_button.set_sensitive(True)
        self.confirm_entry.set_text('')

    def log_operation(self, device, result, message):
        try:
            with open(LOG_PATH, 'a') as handle:
                handle.write(f'{datetime.utcnow().isoformat()} {result} {device} {message}\n')
        except Exception:
            pass

    def show_message(self, text, level):
        dialog = Gtk.MessageDialog(parent=self, flags=0, message_type=level, buttons=Gtk.ButtonsType.OK, text=text)
        dialog.run()
        dialog.destroy()

    def show_error(self, text):
        self.show_message(text, Gtk.MessageType.ERROR)

if __name__ == '__main__':
    app = WipeTool()
    app.connect('destroy', Gtk.main_quit)
    app.show_all()
    Gtk.main()
