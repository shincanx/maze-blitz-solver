"""64-Maze Blitz: fastest Python solver.

Reads a batch of 2D grid mazes and writes the minimum number of
4-directional steps from 'S' to 'E' per maze, or -1 if unreachable.

Input (grading): the single file in /input/<id>.in, answers written to
/output/<id>.out. When /input is absent (local sample check), reads
standard input and writes to standard output.

Method: bitset BFS. The whole grid is one Python int (one bit per cell,
one wall bit padding each row so shifts never wrap across rows). Each
BFS layer is a handful of C-level bigint shifts/ands, so a dense open
grid is solved in a few milliseconds. If the search runs longer than
R+C layers the maze is corridor-like, where a flat deque BFS wins, so
it restarts with that instead. Both are pure stdlib, no dependencies.
"""

import os
import sys

# '.' 'S' 'E' -> '1' (open), '#' -> '0' (wall), for int(x, 2) parsing.
_TAB = bytes.maketrans(b'.#SE', b'1011')
# '#' -> 1 (blocked), everything else -> 0, for the deque BFS visited map.
_WT = bytes([1 if i == 35 else 0 for i in range(256)])


def _deque_bfs(R, C, rows, sr, sc, er, ec):
    """Flat deque BFS over a wall-padded grid. Fast on long corridors."""
    W2 = C + 2
    grid = bytearray(b'#' * W2)
    for row in rows:
        grid += b'#' + row + b'#'
    grid += b'#' * W2
    visited = bytearray(bytes(grid).translate(_WT))
    s = (sr + 1) * W2 + sc + 1
    e = (er + 1) * W2 + ec + 1
    visited[s] = 1
    q = [s]
    append = q.append
    head = 0
    dist = 0
    while head < len(q):
        dist += 1
        end = len(q)
        while head < end:
            cur = q[head]
            head += 1
            nb = cur - 1
            if not visited[nb]:
                if nb == e:
                    return dist
                visited[nb] = 1
                append(nb)
            nb = cur + 1
            if not visited[nb]:
                if nb == e:
                    return dist
                visited[nb] = 1
                append(nb)
            nb = cur - W2
            if not visited[nb]:
                if nb == e:
                    return dist
                visited[nb] = 1
                append(nb)
            nb = cur + W2
            if not visited[nb]:
                if nb == e:
                    return dist
                visited[nb] = 1
                append(nb)
    return -1


def solve_one(R, C, rows):
    """Shortest S->E path length for one maze, or -1."""
    W = C + 1
    # Locate S and E with two C-level finds over the joined grid.
    joined = b''.join(rows)
    si = joined.find(b'S')
    ei = joined.find(b'E')
    sr, sc = divmod(si, C)
    er, ec = divmod(ei, C)
    parts = []
    append = parts.append
    for row in rows:
        append(row.translate(_TAB))
        append(b'0')
    N = R * W
    bits = int(b''.join(parts), 2)
    s_bit = 1 << (N - 1 - (sr * W + sc))
    e_bit = 1 << (N - 1 - (er * W + ec))
    unvisited = bits ^ s_bit
    frontier = s_bit
    dist = 0
    cap = R + C
    while frontier:
        dist += 1
        nf = ((frontier << 1) | (frontier >> 1) |
              (frontier << W) | (frontier >> W)) & unvisited
        if nf & e_bit:
            return dist
        if not nf:
            return -1
        if dist >= cap:
            break
        unvisited ^= nf
        frontier = nf
    return _deque_bfs(R, C, rows, sr, sc, er, ec)


def solve(data):
    toks = data.split()
    if not toks:
        return b''
    n = int(toks[0])
    i = 1
    out = []
    for _ in range(n):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        rows = toks[i:i + R]
        i += R
        out.append(str(solve_one(R, C, rows)))
    return ('\n'.join(out) + '\n').encode()


def main():
    names = []
    try:
        names = os.listdir('/input')
    except OSError:
        pass
    in_name = None
    for nm in names:
        if nm.endswith('.in'):
            in_name = nm
            break
    if in_name is None and names:
        in_name = names[0]
    if in_name is not None:
        with open('/input/' + in_name, 'rb') as f:
            data = f.read()
        result = solve(data)
        stem = in_name[:-3] if in_name.endswith('.in') else in_name
        os.makedirs('/output', exist_ok=True)
        with open('/output/' + stem + '.out', 'wb') as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()
