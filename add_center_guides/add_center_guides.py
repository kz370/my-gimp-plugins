#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import gi
gi.require_version('Gimp', '3.0')
from gi.repository import Gimp, GObject, GLib
import sys

class AddCenterGuides(Gimp.PlugIn):
    def do_query_procedures(self):
        return ['plug-in-add-center-guides']

    def do_create_procedure(self, name):
        procedure = Gimp.ImageProcedure.new(
            self, name, Gimp.PDBProcType.PLUGIN,
            self.run, None
        )
        procedure.set_menu_label("_Add Center Guides")
        procedure.add_menu_path("<Image>/Image/Guides")
        procedure.set_documentation("Add Center Guides", "Adds guides at the center of the image", "kzdev370")
        return procedure

    def run(self, procedure, run_mode, image, drawables, config, data):        
        width = image.get_width()
        height = image.get_height()
        
        # Add guides at center
        image.add_hguide(height // 2)  # Use integer division for cleaner coordinates
        image.add_vguide(width // 2)
        
        # Flush the display to show changes
        Gimp.displays_flush()
        
        return procedure.new_return_values(Gimp.PDBStatusType.SUCCESS, GLib.Error())

Gimp.main(AddCenterGuides.__gtype__, sys.argv)
