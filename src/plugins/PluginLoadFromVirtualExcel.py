#!/usr/bin/env python3
"""

Arelle Plugin for Load From Virtual Excel

This plugin will override the normal command-line behavior of loadFromExcel
by replacing the file path argument with a virtual file.  This custom plugin
must be placed within your arelle installations's plugins folder.

"""

__author__ = "Jason Beach"
__version__ = "0.1.0"
__license__ = "AGPL-3.0"

import os
from arelle.CntlrCmdLine import CntlrCmdLine
from arelle.FileSource import FileSource

__pluginInfo__ = {
    'name': 'My Excel Plugin',
    'version': '1.0',
    'description': 'Intercepts loadFromExcel to use in-memory data.',
    'license': 'Apache-2',
    'Author': 'AGPL-3.0',
    'Module': 'my_excel_plugin'
}

def cntlrCmdLineOptions(parser, *args, **kwargs):
    parser.add_option("--loadFromExcelVirtual", action="store_true",
                      help="Loads taxonomy from an in-memory Excel file.")
    
def cntlrCmdLineXbrlRun(cntlr, options, *args, **kwargs):
    if options.loadFromExcelVirtual:
        from ..utils import create_virtual_excel_file

        virtual_file = create_virtual_excel_file
        virtual_filepath = "memory:///my_taxonomy.xlsx"

        #the FileSource must be updated to handle the memory file.
        #this is the key programmatic step.
        FileSource = FileSource(virtual_filepath, cntlr)
        FileSource.cacheFile(virtual_filepath, virtual_file)

        #call the original loadFromExcel functionality with the virtual file
        from arelle.plugin.loadFromExcel import loadFromExcel as original_load

        #original loadExcel expects a filepath, so we need to work it
        #and ensure the FileSource can resolve our virtual file.
        original_load(cntlr, options, virtual_filepath)

        #this will save the created taxonomy files to the working directory.
        options.saveDTS = 'example'

def cntlrCmdLineXbrlLoad(cntlr, options, *args, **kwargs):
    #ensure our custom option is processed correctly
    pass

def init():
    #registration function for the plugin
    pass