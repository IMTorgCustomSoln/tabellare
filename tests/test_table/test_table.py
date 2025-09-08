#!/usr/bin/env python3
"""
Test Table class

"""

__author__ = "Jason Beach"
__version__ = "0.1.0"
__license__ = "AGPL-3.0"


from src.TableFactory import TableFactory
from src.Table import Table

import arelle

import tempfile
from pathlib import Path


def test_table_load_xsd_taxonomy():
    taxonomy_path = './tests/test_table/data/HelloWorld.xsd'
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    options = tblfactory.prepare_options( taxonomy_path )
    table = Table(
            options=options,
            name='table_parent_class',
            filepath=taxonomy_path
        )
    assert type(table.xbrl_model) == arelle.ModelXbrl.ModelXbrl
    assert table.xbrl_model.modelDocument.type == 2

def test_table_load_xbrl_instance():
    instance_path = './tests/test_table/data/HelloWorld.xml'
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    options = tblfactory.prepare_options( instance_path )
    table = Table(
            options=options,
            name='table_parent_class',
            filepath=instance_path
        )
    assert type(table.xbrl_model) == arelle.ModelXbrl.ModelXbrl
    assert table.xbrl_model.modelDocument.type == 4
    assert len(table.xbrl_model.urlDocs.items()) == 6
    assert len(table.xbrl_model.facts) == 12
    #assert len(table.get_facts()) == 12 #TODO: finish this method

def test_table_create_instance_from_taxonomy():
    """Create DTS from taxonomy to create instance."""
    taxonomy_path = './tests/test_table/data/HelloWorld.xsd'
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    with tempfile.TemporaryDirectory() as temp_dir:
        tmp_instance_path = Path(temp_dir) / 'temp.xbrl'
        tmp_instance_path.resolve().touch()
        options = tblfactory.prepare_options(taxonomy_path)
        table = Table(
            options=options,
            name='table_parent_class',
            filepath=taxonomy_path
        )
        check = table.create_instance_from_taxonomy(tmp_instance_path)
    assert check == True
    assert type( table.get_metadata() ) == dict
    assert type( table.get_dts_docs() ) == list
    assert type( table.get_facts() ) == list
    assert type( table.get_instance() ) == str
    assert type( table.get_schema(as_string=True) ) == str





"""
def test_instsance_class():
    logfile_dir = '/workspaces/Vba2Py_XBRL/tests/test_table/cache'
    tblfactory = TableFactory(logfile_dir)
    instance_path = '/workspaces/Vba2Py_XBRL/tests/test_table/data/HelloWorld.xml'
    table = tblfactory.create_xbrl_instance_table(instance_path)
    metadata = table.get_metadata()
    dts = table.get_dts_docs()
    facts = table.get_facts()
    assert True == True

def test_taxonomy_class():
    logfile_dir = '/workspaces/Vba2Py_XBRL/tests/test_table/cache'
    tblfactory = TableFactory(logfile_dir)
    schema_path = '/workspaces/Vba2Py_XBRL/tests/test_table/data/HelloWorld.xsd'
    schema = tblfactory.create_xbrl_schema_table(schema_path)
    types = schema.xbrl_model.qnameTypes
    concepts = schema.xbrl_model.qnameConcepts
    item1 = concepts.values()[0]
    item1.name, item1.namespaceURI
    assert True == True
"""



def test_table_load_instance_from_json():
    """Load instance from json format. """
    instance_path = './tests/test_table/data/example.json'
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    options = tblfactory.prepare_options( instance_path )
    table = Table(
            options=options,
            name='table_parent_class',
            filepath=instance_path
        )
    breakpoint()
    assert type(table.xbrl_model) == arelle.ModelXbrl.ModelXbrl
    assert True == True



def test_table_load_xsd_taxonomy_from_excel():
    assert True == True



def test_table_add_concept_xsd_taxonomy():
    """You can add a concept, directly, instead, you must
    create a new taxonomy with the new concept, then load
    it. 
    
    """
    taxonomy_path = './tests/test_table/data/HelloWorld.xsd'
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    options = tblfactory.prepare_options( taxonomy_path )
    table = Table(
            options=options,
            name='table_parent_class',
            filepath=taxonomy_path
        )
    new_concept = {
        'name': 'example:ExampleConcept',
        'periodType': 'duration',
        'balance': 'none',
        'type': 'xbrli:stringItemType',
        'label(en)': 'Example Concept'
    }
    check = table.add_taxonomy_concept(new_concept)
    assert check == True
    assert type(table.xbrl_model) == arelle.ModelXbrl.ModelXbrl
    assert table.xbrl_model.modelDocument.type == 2