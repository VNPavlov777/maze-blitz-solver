import os


def sparse(grid, step, start=None, end=None):
    border = b'#' * step
    cells = bytearray(border)
    cells.extend(grid)
    cells.extend(border)
    if start is None:
        start = grid.index(83)
        end = grid.index(69)
    a = [start + step]
    b = [end + step]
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


def monotone(grid, step, top, bottom, c, x):
    # Bit zero is the starting column; increasing bit positions approach x.
    left = min(c, x)
    width = abs(c - x) + 1
    reachable = 1
    for offset in range(top * step + left, bottom * step + left + 1, step):
        row = grid[offset:offset + width]
        if c < x:
            row = row[::-1]
        clear = int(row.translate(TABLE), 2)
        seeds = reachable & clear
        if not seeds:
            return False
        # Adding a seed carries through consecutive open cells up to a wall.
        # Restore all seed bits, including any crossed by another carry.
        reachable = seeds | (clear & ~(clear + seeds))
    return reachable.bit_length() == width


def distance(grid, step):
    start, end = grid.index(83), grid.index(69)
    r, c = divmod(start, step)
    y, x = divmod(end, step)
    top, bottom = (r, y) if r <= y else (y, r)
    left, right = (c, x) if c <= x else (x, c)
    # A clear L reaches the Manhattan lower bound, hence is optimal.
    if ((35 not in grid[r*step+left:r*step+right+1] and
         35 not in grid[top*step+x:bottom*step+x+1:step]) or
        (35 not in grid[y*step+left:y*step+right+1] and
         35 not in grid[top*step+c:bottom*step+c+1:step])):
        return bottom - top + right - left

    # Fail fast if either endpoint is isolated. Row separators block wrap.
    for p in (start, end):
        if not (grid[p-1] == 46 or grid[p+1] == 46 or
                (p >= step and grid[p-step] == 46) or
                (p+step < len(grid) and grid[p+step] == 46)):
            return -1

    walls = grid.count(b'#')
    if walls * 100 >= 37 * len(grid):
        return sparse(grid, step, start, end)
    if walls * 10 < len(grid) and bottom - top > 1:
        upper, lower = (c, x) if r < y else (x, c)
        if monotone(grid, step, top, bottom, upper, lower):
            return bottom - top + right - left
    return waves(grid, step, start, end)


def waves(grid, step, start, end):
    # LF supplies a blocked column. A move off either end has no free bit.
    last = len(grid) - 1
    a = 1 << (last - start)
    b = 1 << (last - end)
    unseen = int(grid.translate(TABLE), 2) ^ a ^ b
    # Each expansion advances the sum of the two BFS radii by one.
    # Adjacent explored regions must first touch at their outer layers.
    budget = 2 * (len(grid) // step + step)
    for depth in range(1, budget + 1):
        neighbors = (a << 1) | (a >> 1) | (a << step) | (a >> step)
        if neighbors & b:
            return depth
        layer = neighbors & unseen
        if not layer:
            return -1
        unseen ^= layer
        a, b = b, layer
    # A long winding corridor is cheaper with explicit cell frontiers.
    return sparse(grid, step, start, end)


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


def main(src='/input', dst='/output'):
    name, = os.listdir(src)
    with open(src + '/' + name, 'rb') as source:
        result = solve(source.read())
    with open(dst + '/' + name[:-3] + '.out', 'wb') as target:
        target.write(result.encode())


if __name__ == '__main__':
    main(os.getenv('MAKEFUN_INPUT_DIR', '/input'),
         os.getenv('MAKEFUN_OUTPUT_DIR', '/output'))
