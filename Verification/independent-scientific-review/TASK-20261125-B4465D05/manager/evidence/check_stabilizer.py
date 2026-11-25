"""Rank of the invariance constraints on a 4-dimensional symmetric bilinear form."""
from fractions import Fraction
from itertools import combinations_with_replacement


def constraints(transform):
    pairs = list(combinations_with_replacement(range(4), 2))
    rows = []
    for i, j in pairs:
        row = []
        for k, l in pairs:
            coefficient = transform[k][i] * transform[l][j]
            if k != l:
                coefficient += transform[l][i] * transform[k][j]
            row.append(Fraction(coefficient - int((i, j) == (k, l))))
        rows.append(row)
    return rows


def rank(rows):
    mat = [row.copy() for row in rows]
    lead = 0
    for col in range(len(mat[0])):
        pivot = next((k for k in range(lead, len(mat)) if mat[k][col]), None)
        if pivot is None:
            continue
        mat[lead], mat[pivot] = mat[pivot], mat[lead]
        for row in range(lead + 1, len(mat)):
            factor = mat[row][col] / mat[lead][col]
            mat[row] = [a - factor*b for a, b in zip(mat[row], mat[lead])]
        lead += 1
    return lead


if __name__ == '__main__':
    dilation = [[int(i == j) * (1 if i == 0 else 2) for j in range(4)] for i in range(4)]
    shear = [[int(i == j) + int(i == 0 and j == 1) for j in range(4)] for i in range(4)]
    assert [row[0] for row in dilation] == [row[0] for row in shear] == [1, 0, 0, 0]
    first = constraints(dilation)
    ranks = [rank(first), rank(first + constraints(shear))]
    assert ranks == [9, 10]
    print('Ten independent entries of a symmetric form. Constraint ranks are 9 for transverse dilation and 10 with the added shear.')
