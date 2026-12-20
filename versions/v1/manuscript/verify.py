from collections import Counter
from itertools import combinations, product


class Field:
    def __init__(self, order, modulus):
        self.elements = range(order)
        self.mul = tuple(tuple(self.multiply(left, right, order, modulus)
                               for right in self.elements) for left in self.elements)
        self.inv = (0,) + tuple(row.index(1) for row in self.mul[1:])

    @staticmethod
    def multiply(left, right, order, modulus):
        result = 0
        while right:
            if right & 1:
                result ^= left
            right >>= 1
            left <<= 1
            if left & order:
                left ^= modulus
        return result

    def dot(self, left, right):
        result = 0
        for a, b in zip(left, right, strict=True):
            result ^= self.mul[a][b]
        return result

    def determinant(self, rows):
        if not rows:
            return 1
        return self.dot(rows[0], tuple(self.determinant(tuple(row[:idx] + row[idx+1:]
                                                               for row in rows[1:]))
                                       for idx in range(len(rows))))

    def pivot(self, columns, dimension):
        for indices in combinations(range(dimension), len(columns)):
            rows = tuple(tuple(col[idx] for col in columns) for idx in indices)
            det = self.determinant(rows)
            if det:
                return indices, rows, det
        return None

    def solve(self, pivot, vector):
        indices, rows, det = pivot
        return tuple(self.mul[self.inv[det]][self.determinant(tuple(row[:idx] + (vector[pos],) + row[idx+1:]
                                                                  for pos, row in zip(indices, rows, strict=True)))]
                     for idx in range(len(rows)))

    def basis_indices(self, columns, dimension, initial=()):
        selected = list(initial)
        indices = []
        for idx, column in enumerate(columns):
            if self.pivot((*selected, column), dimension) is not None:
                selected.append(column)
                indices.append(idx)
        return tuple(indices)

    def frame(self, kernel_matrix, image_matrix):
        dimension = len(kernel_matrix)
        d_columns = tuple(zip(*kernel_matrix))
        im_columns = tuple(zip(*image_matrix))
        im_basis = tuple(im_columns[idx] for idx in self.basis_indices(im_columns, dimension))
        dependent = self.basis_indices(d_columns, dimension)
        pivot = self.pivot(tuple(d_columns[idx] for idx in dependent), dimension)
        free_vectors = []
        for idx in range(dimension):
            if idx not in dependent:
                vector = [0] * dimension
                vector[idx] = 1
                for pos, val in zip(dependent, self.solve(pivot, d_columns[idx]), strict=True):
                    vector[pos] = val
                free_vectors.append(tuple(vector))
        extras = self.basis_indices(free_vectors, dimension, im_basis)
        return im_basis + tuple(free_vectors[idx] for idx in extras)

    def rank(self, matrix):
        rows = [list(row) for row in matrix]
        count = 0
        for col in range(len(matrix)):
            pivot = next((idx for idx in range(count, len(rows)) if rows[idx][col]), None)
            if pivot is None:
                continue
            rows[count], rows[pivot] = rows[pivot], rows[count]
            for row in rows[count+1:]:
                factor = self.mul[row[col]][self.inv[rows[count][col]]]
                for idx in range(col, len(matrix)):
                    row[idx] ^= self.mul[factor][rows[count][idx]]
            count += 1
        return count

    def square(self, matrix):
        return tuple(tuple(self.mul[value][value] for value in row) for row in matrix)


def block(matrix, size):
    return tuple(row[:size] for row in matrix[:size])


def apply_map(field, matrix):
    if not matrix:
        return ()
    size = len(matrix) - 1
    lead = block(matrix, size)
    out = apply_map(field, lead)
    source = field.frame(lead, lead)
    target = field.frame(tuple(zip(*out)), out)
    coeff = field.solve(field.pivot(source, size), tuple(row[-1] for row in matrix[:-1]))
    column = tuple(field.dot(row, coeff) for row in zip(*target)) if target else (0,) * size
    diag = field.dot(column, (1,) * size)
    return tuple(row + (value,) for row, value in zip(out, column, strict=True)) + ((0,) * size + (diag,),)


def check_domain(field, size, prime_outputs):
    q = len(field.elements)
    vectors = tuple(product(field.elements, repeat=size))
    kernels = Counter()

    def kernel(rows):
        return frozenset(x for x in vectors if all(field.dot(row, x) == 0 for row in rows))

    positions = tuple((row, col) for row in range(size) for col in range(row, size))
    gram_zero = set()
    images = set()
    min_fiber = {}
    for values in product(field.elements, repeat=len(positions)):
        rows = [[0] * size for _ in range(size)]
        for (row, col), val in zip(positions, values, strict=True):
            rows[row][col] = val
        matrix = tuple(map(tuple, rows))
        cols = tuple(zip(*matrix))
        if not any(field.dot(left, right) for idx, left in enumerate(cols) for right in cols[idx:]):
            gram_zero.add(matrix)
        if any(field.dot(row, col) for row in matrix for col in cols):
            continue
        image = apply_map(field, matrix)
        h = kernel(matrix)
        if h != kernel(image):
            raise AssertionError(('kernel', matrix, image))
        kernels[h] += 1
        if image in images or field.rank(matrix) != field.rank(image):
            raise AssertionError(('rank or injectivity', matrix, image))
        images.add(image)
        if field.square(image) != apply_map(field, field.square(matrix)):
            raise AssertionError(('Frobenius', matrix))
        for cut in range(size):
            if apply_map(field, block(matrix, cut)) != block(image, cut):
                raise AssertionError(('truncation', matrix, cut))
        if all(value in (0, 1) for value in values):
            min_fiber[matrix] = image
    if images != gram_zero:
        raise AssertionError(('image differs from Gram-zero fiber', size))
    for h, observed in kernels.items():
        expected, rank = 1, 0
        for j in range(size):
            if not any(x[j] and not any(x[j+1:]) for x in h):
                expected *= q**(j-rank) - q**rank
                rank += 1
        if expected != observed:
            raise AssertionError(('kernel count', h, expected, observed))
    if prime_outputs is not None and min_fiber != prime_outputs:
        raise AssertionError(('prime-field inclusion', size))
    return len(images), min_fiber


def main():
    prime_outputs = {}
    for order, modulus, max_size in ((2, 0b11, 5), (4, 0b111, 3), (8, 0b1011, 3)):
        field = Field(order, modulus)
        for size in range(max_size + 1):
            count, min_fiber = check_domain(field, size, None if order == 2 else prime_outputs[size])
            if order == 2:
                prime_outputs[size] = min_fiber
            print(f'F_{order} n={size} | {count} per fiber | rank, kernel, fixed-kernel counts, Frobenius and truncation agree'
                  + (' | prime-field inclusion agrees' if order != 2 else ''), flush=True)


if __name__ == '__main__':
    main()
