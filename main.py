import os


def sparse(grid, step):
    border = b'#' * step
    cells = bytearray(border + grid + border)
    a, b = [cells.index(83)], [cells.index(69)]
    mine, other = 83, 69
    depth = 0
    while a and b:
        if len(a) > len(b):
            a, b = b, a
            mine, other = other, mine
        depth += 1
        layer = []
        for p in a:
            q = p - 1
            c = cells[q]
            if c == 46:
                cells[q] = mine
                layer.append(q)
            elif c == other:
                return depth
            q = p + 1
            c = cells[q]
            if c == 46:
                cells[q] = mine
                layer.append(q)
            elif c == other:
                return depth
            q = p - step
            c = cells[q]
            if c == 46:
                cells[q] = mine
                layer.append(q)
            elif c == other:
                return depth
            q = p + step
            c = cells[q]
            if c == 46:
                cells[q] = mine
                layer.append(q)
            elif c == other:
                return depth
        a = layer
    return -1


TABLE = bytes.maketrans(b'.SE#\n', b'11100')


def distance(grid, step):
    # Narrow corridors usually have very small frontiers.
    if grid.count(b'#') * 100 >= 37 * len(grid):
        return sparse(grid, step)
    # Each LF is a blocked column. The first byte is the most significant bit.
    n = len(grid) - 1
    wave = 1 << (n - grid.index(83))
    goal = 1 << (n - grid.index(69))
    free = int(grid.translate(TABLE), 2) ^ wave
    depth = 0
    # Limit wide-integer work even for winding paths in mostly open grids.
    limit = 2 * (len(grid) // step + step)
    while wave and depth < limit:
        wave = ((wave >> 1) | (wave << 1) | (wave >> step) | (wave << step)) & free
        depth += 1
        if wave & goal:
            return depth
        free ^= wave
    return sparse(grid, step) if wave else -1


def solve(data):
    end = data.index(b'\n')
    pos = end + 1
    answers = []
    for _ in range(int(data[:end])):
        end = data.index(b'\n', pos)
        rows, cols = map(int, data[pos:end].split())
        pos = end + 1
        stop = pos + rows * (cols + 1)
        answers.append(str(distance(data[pos:stop], cols + 1)))
        pos = stop
    return '\n'.join(answers) + '\n'


if __name__ == '__main__':
    name, = os.listdir('/input')
    with open('/input/' + name, 'rb') as source:
        result = solve(source.read())
    with open('/output/' + name[:-3] + '.out', 'wb') as target:
        target.write(result.encode())

