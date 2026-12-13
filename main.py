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

    # Narrow corridors usually have very small frontiers.
    if grid.count(b'#') * 100 >= 37 * len(grid):
        return sparse(grid, step)
    # Each LF is a blocked column. The first byte is the most significant bit.
    n = len(grid) - 1
    wave = 1 << (n - start)
    goal = 1 << (n - end)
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


def main(src='/input', dst='/output'):
    name, = os.listdir(src)
    with open(src + '/' + name, 'rb') as source:
        result = solve(source.read())
    with open(dst + '/' + name[:-3] + '.out', 'wb') as target:
        target.write(result.encode())


if __name__ == '__main__':
    main(os.getenv('MAKEFUN_INPUT_DIR', '/input'),
         os.getenv('MAKEFUN_OUTPUT_DIR', '/output'))
