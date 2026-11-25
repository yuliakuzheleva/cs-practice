import numpy as np
def make_table(rows, columns):
    table = np.arange(rows*columns).reshape(rows, columns)
    return table.tolist()
def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    table = np.array((matrix))
    return table[row_start:row_stop, column_start:column_stop].tolist()
def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    table = matrix.copy()
    table[row_start:row_stop, column_start:column_stop]=value
    return table.tolist()
