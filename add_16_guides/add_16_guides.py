#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import gi
gi.require_version('Gimp', '3.0')
from gi.repository import Gimp, GObject, GLib
import sys

class Add16Guides(Gimp.PlugIn):
    def do_query_procedures(self):
        return ['plug-in-add-16-guides']

    def do_create_procedure(self, name):
        procedure = Gimp.ImageProcedure.new(
            self, name, Gimp.PDBProcType.PLUGIN,
            self.run, None
        )
        procedure.set_menu_label("_Add 16 Guides")
        procedure.add_menu_path("<Image>/Image/Guides")
        procedure.set_documentation("Add 16 Guides", "Adds 16 vertical and horizontal guides evenly spaced", "kzdev370")
        return procedure

    def run(self, procedure, run_mode, image, drawables, config, data):        
        width = image.get_width()
        height = image.get_height()

        # Add 16 vertical guides
        spacing_v = width / 17
        for i in range(1, 17):
            image.add_vguide(int(i * spacing_v))

        # Add 16 horizontal guides
        spacing_h = height / 17
        for i in range(1, 17):
            image.add_hguide(int(i * spacing_h))

        Gimp.displays_flush()
        return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())

Gimp.main(Add16Guides.__gtype__, sys.argv)
