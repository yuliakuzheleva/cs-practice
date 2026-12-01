import numpy as np
def make_table(rows, columns):
    table = np.arange(rows*columns).reshape(rows, columns)
    return table.tolist()
def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    table = np.array(matrix)
    return table[row_start:row_stop, column_start:column_stop].tolist()
def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    table = np.array(matrix(dtype=float).copy())
    table[row_start:row_stop, column_start:column_stop]=value
    return table.tolist()
def matrix_vector_product(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    result = a @ b
    return result.tolist()
def matrix_multiply(left, right):
    a = np.array(left)
    b = np.array(right)
    result = a @ b
    return result.tolist()
def transpose_matrix(matrix):
    a = np.array(matrix)
    return a.T.tolist()
def solve_system(matrix, vector):
    a = np.array(matrix)
    b = np.array(vector)
    x = np.linalg.solve(a, b)
    return x.tolist()
def tensor_channel_mean(tensor):
    a = np.array(tensor)
    res = a.mean(axis=-1)
    return res.tolist()
def point_distance(first, second):
    a = np.array(first)
    b = np.array(second)
    res = np.linalg.norm(a-b)
    return(round(float(res), 6))