#!/usr/bin/env python3
"""

T Account Class

"""

__author__ = "Jason Beach"
__version__ = "0.1.0"
__license__ = "AGPL-3.0"

from .Table import Table

import pandas as pd
import tabulate



# Rules for constraints

def RULE_only_two_columns(self):
    """Taccount can only have two columns (in addition to the Event)."""
    cols_with_index = 2 + 1
    return self.virtual_fact_df.columns.__len__() == cols_with_index

def RULE_both_sides_balance(self):
    """(informal, method-2) Both sides (debit, credit) of the T-chart
    must sum (balance) to equal amount.

    Double-Entry Bookeeping - must have two entries (debit, credit)
    for each transaction.
    """
    return self.virtual_fact_df.iloc[:, 1].sum() == self.virtual_fact_df.iloc[:, 2].sum()

def RULE_two_entries_for_each_transaction(self):
    """(formal, method-1) Taccount represents Double-Entry Bookeeping - must have
    two entries (debit, credit) for each transaction.

    TODO: make for multiple accounts for FlowOfFunds - how to collect all T-account objects???
    """
    checks = []
    for unique_event in self.virtual_fact_df['Event'].values.unique():
        entries = self.virtual_fact_df[self.virtual_fact_df['Event'] == unique_event]
        check = len(entries) == 2
        checks.append(check)
    return all(checks)




class Taccount(Table):
    """T-account class

    Typically used with informal method-2 because synchronization between multiple objects
    is not a possible.

    TODO:godley table, or another?
    
    Needs:
        * crud rows
        * crud constraints to ensure compliance
        * display
        * link with other T-accounts for quadruple accounting

    Note:
        * there are two approaches to using T-accounts as an analytic tool:
            - method 1: formal - two (or more) T-charts, one for each entry, used in the Event
            - method 2: informal - one T-chart, use an account for both entries in each Event
        * for both methods, determine debits / credits:
            - incr in Debits: Drawings / Dividends, Expenses, Assets
            - incr in Credits: Liability, Equity, Revenue
        * in formal method-1, equity (balance) is sometimes used an the column location (debit or credit) is
        determined by the represented account title, such as below [ref]()
            - Assets (debit) = Liabilities (credit) + Equity (credit)
            - Revenue (credit) or Expense (debit)
        
    """

    def __init__(self, options, name, path_or_str=None, initial_equity=None, equity_debit_side=True, column_names=['Event', 'Debit', 'Credit']):
        super().__init__(options, name, path_or_str)
        if column_names[0] != 'Event':
            raise Exception(f'the first column {column_names[0]} msut be `Event`')
        self.virtual_fact_df = pd.DataFrame(columns=column_names)
        self.equity_row = {}
        self.equity_debit_side = equity_debit_side
        if initial_equity:
            column_names = self.virtual_fact_df.columns
            if equity_debit_side:
                self.equity_row = {column_names[0]: 'equity', column_names[1]: initial_equity, column_names[2]: None}
            else:
                self.equity_row = {column_names[0]: 'equity', column_names[1]: None, column_names[2]: initial_equity}
        self.constraints = {
            'RULE_only_two_columns': RULE_only_two_columns,
            'RULE_both_sides_balance': RULE_both_sides_balance
        }

    def __repr__(self):
        print( self.tabulate() )
        return type(self)
    
    def add_facts(self, list_of_dicts, return_df=False):
        """..."""
        df = self.virtual_fact_df.copy(deep=True)
        if type(list_of_dicts) != list:
            list_of_dicts = list(list_of_dicts)
        max_idx = df.index.max() if pd.isna(df.index.max()) == False else 0
        for idx, dict in enumerate( list_of_dicts ):
            current_idx = max_idx + idx + 1
            df.loc[current_idx] = dict
        if not return_df:
            self.virtual_fact_df = df
        return df
    
    def remove_facts(self, index_list):
        """..."""
        if type(index_list) != list:
            index_list = [index_list]
        self.virtual_fact_df.drop(
            index = self.virtual_fact_df.index[index_list],
            inplace = True
        )
    
    def get_rows(self, use_initial_equity=False):
        """..."""
        rows = []
        final_equity = None
        df = self.virtual_fact_df.copy(deep=True)
        for row in df.values:
            if row[1] != None:
                new_row = f'{row[0]} {row[1]}'
                rows.append([new_row, ''])
            else:
                new_row = f'{row[0]} {row[2]}'
                rows.append(['', new_row])
        if use_initial_equity and self.equity_row:
            column_names = self.virtual_fact_df.columns
            if self.equity_debit_side:
                equity_column = column_names[1]
                final_equity = self.equity_row[equity_column] - df[equity_column].sum()
                new_row = f'equity {final_equity}'
                rows.append([new_row, ''])
            else:
                equity_column = column_names[2]
                final_equity = self.equity_row[equity_column] - df[equity_column].sum()
                new_row = f'equity {final_equity}'
                rows.append(['', new_row])
        return rows
    
    def to_table(self, use_initial_equity=False):
        rows = self.get_rows(use_initial_equity=use_initial_equity)
        headers = self.virtual_fact_df.columns[1:]
        return self.name + '\n' + tabulate.tabulate(rows, headers=headers, tablefmt="grid")