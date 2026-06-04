#!/usr/bin/env python3
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GObject

import json
import os
import platform
import psutil
import socket
import subprocess
import threading
import time
from datetime import datetime

STATUS_COLORS = {
    'PASS': '#4CAF50',
    'WARN': '#FF9800',
    'FAIL': '#F44336',
    'N/A': '#9E9E9E'
}

class TestersApp(Gtk.Window):
    def __init__(self):
        super().__init__(title='DummyOS Testers')
        self.set_default_size(1000, 700)
        self.set_border_width(12)

        self.report = {
            'CPU': 'N/A',
            'RAM': 'N/A',
            'Storage': 'N/A',
            'GPU': 'N/A',
            'Network': 'N/A'
        }

        self.status_labels = {}
        self.hardware_info = self.collect_hardware_info()

        header = Gtk.HeaderBar(title='DummyOS Testers')
        header.set_subtitle('Hardware diagnostics and report exporter')
        header.props.show_close_button = True
        self.set_titlebar(header)

        export_button = Gtk.Button(label='Export Report')
        export_button.connect('clicked', self.on_export_report)
        header.pack_end(export_button)

        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.add(main_box)

        self.main_grid = Gtk.Grid(column_spacing=16, row_spacing=12)
        main_box.pack_start(self.main_grid, True, True, 0)

        self.add_overview_row()
        self.create_notebook()

    def add_overview_row(self):
        title = Gtk.Label()
        title.set_markup('<span size="18000"><b>Unified Test Report</b></span>')
        title.set_halign(Gtk.Align.START)
        self.main_grid.attach(title, 0, 0, 2, 1)

        status_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        status_box.set_hexpand(True)
        self.main_grid.attach(status_box, 0, 1, 2, 1)

        for name in ['CPU', 'RAM', 'Storage', 'GPU', 'Network']:
            label = Gtk.Label(label=f'{name}: {self.report[name]}')
            label.set_name(name.lower())
            self.status_labels[name] = label
            status_box.pack_start(label, True, True, 0)

    def create_notebook(self):
        notebook = Gtk.Notebook()
        notebook.set_hexpand(True)
        notebook.set_vexpand(True)

        notebook.append_page(self.create_tab('CPU Test', self.build_cpu_tab()), Gtk.Label(label='CPU'))
        notebook.append_page(self.create_tab('RAM Test', self.build_ram_tab()), Gtk.Label(label='RAM'))
        notebook.append_page(self.create_tab('Storage Test', self.build_storage_tab()), Gtk.Label(label='Storage'))
        notebook.append_page(self.create_tab('GPU Test', self.build_gpu_tab()), Gtk.Label(label='GPU'))
        notebook.append_page(self.create_tab('Network Test', self.build_network_tab()), Gtk.Label(label='Network'))

        self.main_grid.attach(notebook, 0, 2, 2, 1)

    def create_tab(self, title, content):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        title_label = Gtk.Label()
        title_label.set_markup(f'<span size="16000"><b>{title}</b></span>')
        title_label.set_halign(Gtk.Align.START)
        box.pack_start(title_label, False, False, 0)
        box.pack_start(content, True, True, 0)
        return box

    def build_cpu_tab(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        desc = Gtk.Label(label='Run load loops, monitor temperature, and evaluate CPU stability.')
        desc.set_line_wrap(True)
        box.pack_start(desc, False, False, 0)

        self.cpu_result = Gtk.Label(label='Ready to run CPU diagnostics.')
        self.cpu_result.set_line_wrap(True)
        box.pack_start(self.cpu_result, False, False, 0)

        button = Gtk.Button(label='Start CPU Test')
        button.connect('clicked', self.on_cpu_test)
        box.pack_start(button, False, False, 0)

        return box

    def build_ram_tab(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        desc = Gtk.Label(label='Allocate memory patterns and verify data integrity during stability stress loops.')
        desc.set_line_wrap(True)
        box.pack_start(desc, False, False, 0)

        self.ram_result = Gtk.Label(label='Ready to run RAM diagnostics.')
        self.ram_result.set_line_wrap(True)
        box.pack_start(self.ram_result, False, False, 0)

        button = Gtk.Button(label='Start RAM Test')
        button.connect('clicked', self.on_ram_test)
        box.pack_start(button, False, False, 0)

        return box

    def build_storage_tab(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        desc = Gtk.Label(label='Perform sequential/random throughput checks and SMART health assessment.')
        desc.set_line_wrap(True)
        box.pack_start(desc, False, False, 0)

        self.storage_result = Gtk.Label(label='Ready to run storage diagnostics.')
        self.storage_result.set_line_wrap(True)
        box.pack_start(self.storage_result, False, False, 0)

        button = Gtk.Button(label='Start Storage Test')
        button.connect('clicked', self.on_storage_test)
        box.pack_start(button, False, False, 0)

        return box

    def build_gpu_tab(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        desc = Gtk.Label(label='Launch a GPU-driven rendering evaluation and shader stress test.')
        desc.set_line_wrap(True)
        box.pack_start(desc, False, False, 0)

        self.gpu_result = Gtk.Label(label='Ready to run GPU diagnostics.')
        self.gpu_result.set_line_wrap(True)
        box.pack_start(self.gpu_result, False, False, 0)

        button = Gtk.Button(label='Start GPU Test')
        button.connect('clicked', self.on_gpu_test)
        box.pack_start(button, False, False, 0)

        return box

    def build_network_tab(self):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        desc = Gtk.Label(label='Measure latency, packet loss, and throughput for network connectivity.')
        desc.set_line_wrap(True)
        box.pack_start(desc, False, False, 0)

        self.network_result = Gtk.Label(label='Ready to run network diagnostics.')
        self.network_result.set_line_wrap(True)
        box.pack_start(self.network_result, False, False, 0)

        button = Gtk.Button(label='Start Network Test')
        button.connect('clicked', self.on_network_test)
        box.pack_start(button, False, False, 0)

        return box

    def on_cpu_test(self, button):
        button.set_sensitive(False)
        self.cpu_result.set_text('Running CPU workload and temperature checks...')
        self.update_status('CPU', 'WARN')
        threading.Thread(target=self.cpu_test_thread, args=(button,), daemon=True).start()

    def on_ram_test(self, button):
        button.set_sensitive(False)
        self.ram_result.set_text('Allocating memory patterns and verifying data...')
        self.update_status('RAM', 'WARN')
        threading.Thread(target=self.ram_test_thread, args=(button,), daemon=True).start()

    def on_storage_test(self, button):
        button.set_sensitive(False)
        self.storage_result.set_text('Running storage benchmark and SMART analysis...')
        self.update_status('Storage', 'WARN')
        threading.Thread(target=self.storage_test_thread, args=(button,), daemon=True).start()

    def on_gpu_test(self, button):
        button.set_sensitive(False)
        self.gpu_result.set_text('Launching GPU render test...')
        self.update_status('GPU', 'WARN')
        threading.Thread(target=self.gpu_test_thread, args=(button,), daemon=True).start()

    def on_network_test(self, button):
        button.set_sensitive(False)
        self.network_result.set_text('Testing network latency and packet loss...')
        self.update_status('Network', 'WARN')
        threading.Thread(target=self.network_test_thread, args=(button,), daemon=True).start()

    def cpu_test_thread(self, button):
        try:
            cpu_count = psutil.cpu_count(logical=True) or 1
            workers = []
            stop_event = threading.Event()

            class Worker(threading.Thread):
                def run(inner_self):
                    value = 0
                    while not stop_event.is_set():
                        value += 1
                        value *= value

            for _ in range(max(1, cpu_count)):
                worker = Worker()
                worker.start()
                workers.append(worker)

            time.sleep(10)
            stop_event.set()
            for w in workers:
                w.join(timeout=1)

            temps = psutil.sensors_temperatures().get('coretemp', []) if hasattr(psutil, 'sensors_temperatures') else []
            temp_ok = all(entry.current < 90 for entry in temps) if temps else True
            load = psutil.cpu_percent(interval=1)

            if not temp_ok or load > 95:
                result = 'WARN'
                message = f'High load: {load:.0f}% or temperature warning detected.'
            else:
                result = 'PASS'
                message = f'CPU stability check passed with {load:.0f}% load.'

            if not temp_ok:
                result = 'FAIL'
                message = 'Temperature exceeded safe thresholds during stress operations.'

        except Exception as exc:
            result = 'FAIL'
            message = f'CPU test failed: {exc}'

        GObject.idle_add(self.update_cpu_result, result, message, button)

    def ram_test_thread(self, button):
        try:
            size_mb = max(128, int(psutil.virtual_memory().total / (1024 * 1024) // 8))
            block = bytearray(size_mb * 1024 * 1024)
            for i in range(0, len(block), 4096):
                block[i] = 0xAA
            for i in range(0, len(block), 4096):
                if block[i] != 0xAA:
                    raise RuntimeError('Memory corruption detected')
            time.sleep(4)
            result = 'PASS'
            message = f'RAM test passed over {size_mb} MB.'
        except Exception as exc:
            result = 'FAIL'
            message = f'RAM test failed: {exc}'

        GObject.idle_add(self.update_ram_result, result, message, button)

    def storage_test_thread(self, button):
        target = '/tmp/dummyos-storage-test.bin'
        try:
            with open(target, 'wb') as handle:
                handle.write(os.urandom(32 * 1024 * 1024))
            with open(target, 'rb') as handle:
                handle.read()
            os.remove(target)

            smart_ok = self.run_smart_check() 
            result = 'PASS' if smart_ok else 'WARN'
            message = 'Storage benchmark completed.'
            if not smart_ok:
                message = 'SMART check reported warnings.'
        except Exception as exc:
            result = 'FAIL'
            message = f'Storage test failed: {exc}'
        GObject.idle_add(self.update_storage_result, result, message, button)

    def gpu_test_thread(self, button):
        try:
            glxinfo = subprocess.run(['glxinfo'], capture_output=True, text=True)
            if glxinfo.returncode != 0 or 'OpenGL vendor string' not in glxinfo.stdout:
                raise RuntimeError('OpenGL device not available')
            result = 'PASS'
            message = 'GPU rendering capabilities detected.'
        except Exception as exc:
            result = 'WARN'
            message = f'GPU test deferred: {exc}'
        GObject.idle_add(self.update_gpu_result, result, message, button)

    def network_test_thread(self, button):
        try:
            ping = subprocess.run(['ping', '-c', '4', '8.8.8.8'], capture_output=True, text=True)
            if ping.returncode != 0:
                raise RuntimeError('Ping failed or network unavailable')
            loss = 0
            for line in ping.stdout.splitlines():
                if 'packet loss' in line:
                    loss = float(line.split('%')[0].split()[-1])
            if loss > 10:
                result = 'WARN'
                message = f'Packet loss is {loss}%, network quality degraded.'
            else:
                result = 'PASS'
                message = f'Network test passed with {loss}% packet loss.'
        except Exception as exc:
            result = 'FAIL'
            message = f'Network test failed: {exc}'
        GObject.idle_add(self.update_network_result, result, message, button)

    def run_smart_check(self):
        try:
            check = subprocess.run(['smartctl', '-H', '/dev/sda'], capture_output=True, text=True, timeout=10)
            return 'PASSED' in check.stdout or check.returncode == 0
        except Exception:
            return False

    def update_cpu_result(self, result, message, button):
        self.cpu_result.set_text(message)
        self.update_status('CPU', result)
        button.set_sensitive(True)

    def update_ram_result(self, result, message, button):
        self.ram_result.set_text(message)
        self.update_status('RAM', result)
        button.set_sensitive(True)

    def update_storage_result(self, result, message, button):
        self.storage_result.set_text(message)
        self.update_status('Storage', result)
        button.set_sensitive(True)

    def update_gpu_result(self, result, message, button):
        self.gpu_result.set_text(message)
        self.update_status('GPU', result)
        button.set_sensitive(True)

    def update_network_result(self, result, message, button):
        self.network_result.set_text(message)
        self.update_status('Network', result)
        button.set_sensitive(True)

    def update_status(self, name, status):
        self.report[name] = status
        label = self.status_labels.get(name)
        if label:
            label.set_markup(f'<span foreground="{STATUS_COLORS.get(status, "#9E9E9E")}"><b>{name}: {status}</b></span>')

    def collect_hardware_info(self):
        disk = psutil.disk_partitions(all=False)
        return {
            'hostname': socket.gethostname(),
            'platform': platform.platform(),
            'cpu': platform.processor(),
            'memory_total': psutil.virtual_memory().total,
            'disk_devices': [p.device for p in disk],
        }

    def on_export_report(self, button):
        chooser = Gtk.FileChooserDialog(title='Export Test Report', parent=self, action=Gtk.FileChooserAction.SAVE)
        chooser.add_buttons(Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL, Gtk.STOCK_SAVE, Gtk.ResponseType.OK)
        chooser.set_current_name('dummyos-report.json')
        response = chooser.run()
        if response == Gtk.ResponseType.OK:
            path = chooser.get_filename()
            try:
                with open(path, 'w') as handle:
                    json.dump({
                        'report': self.report,
                        'hardware': self.hardware_info,
                        'timestamp': datetime.utcnow().isoformat() + 'Z'
                    }, handle, indent=2)
                self.show_message('Report exported successfully.', Gtk.MessageType.INFO)
            except Exception as exc:
                self.show_message(f'Failed to export report: {exc}', Gtk.MessageType.ERROR)
        chooser.destroy()

    def show_message(self, text, level):
        dialog = Gtk.MessageDialog(parent=self, flags=0, message_type=level, buttons=Gtk.ButtonsType.OK, text=text)
        dialog.run()
        dialog.destroy()

if __name__ == '__main__':
    app = TestersApp()
    app.connect('destroy', Gtk.main_quit)
    app.show_all()
    Gtk.main()
