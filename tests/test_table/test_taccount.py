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



def test_taccount_in_memory_without_initial_equity():
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    tacct = tblfactory.create_xbrl_instance_table(
        name='Flow Of Funds',
        column_names = ['Event', 'Source', 'Use']
    )
    initial_facts = [
        {'Event': 'deposit', 'Source': None, 'Use': 100},
    ]
    tacct.add_facts(initial_facts)
    new_facts = [
        {'Event': 'deposit', 'Source': None, 'Use': 100},
        {'Event': 'deposit', 'Source': None, 'Use': 200},
        {'Event': 'loan', 'Source': 1000, 'Use': None},
    ]
    tacct.add_facts(new_facts)
    tacct.remove_facts(index_list=0)
    table = tacct.to_table()
    assert type(table) == str
    assert tacct.virtual_fact_df.shape[0] == 3

def test_taccount_in_memory_with_initial_equity():
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    tacct = tblfactory.create_xbrl_instance_table(
        name='T-account (informal method)',
        initial_equity=400,
        equity_debit_side=False
    )
    new_facts = [
        {'Event': 'deposit', 'Debit': None, 'Credit': 100},
        {'Event': 'deposit', 'Debit': None, 'Credit': 200},
        {'Event': 'loan', 'Debit': 1000, 'Credit': None},
    ]
    tacct.add_facts(new_facts)
    tacct.remove_facts(index_list=0)
    table = tacct.to_table(use_initial_equity=True)
    assert tacct.get_constraints()['all'] == True
    assert type(table) == str
    assert tacct.virtual_fact_df.shape[0] == 2

def test_taccount_local_disk_cache():
    working_dir = './tests/test_table/'
    tblfactory = TableFactory(working_dir)
    with tempfile.TemporaryDirectory() as temp_dir:
        tmp_instance_path = Path(temp_dir) / 'temp.xbrl'
        tmp_instance_path.resolve().touch()
        tacct = tblfactory.create_xbrl_instance_table(tmp_instance_path)
    table = tacct.to_table()
    assert type(table) == str
    assert tacct.virtual_fact_df.shape[0] == 3