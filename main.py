import os


def distance(grid, step):
    border = b'#' * step
    cells = bytearray(border + grid + border)
    layer = [cells.index(83)]
    depth = 0
    while layer:
        depth += 1
        following = []
        for p in layer:
            for q in (p - 1, p + 1, p - step, p + step):
                if cells[q] == 46:
                    cells[q] = 35
                    following.append(q)
                elif cells[q] == 69:
                    return depth
        layer = following
    return -1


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

