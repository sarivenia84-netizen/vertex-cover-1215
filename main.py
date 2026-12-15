import os


def solve(data):
    tokens = map(int, data.split())
    t = next(tokens)
    answers = []

    for _ in range(t):
        n = next(tokens)
        m = next(tokens)
        adj = [0] * n

        for _ in range(m):
            u = next(tokens)
            v = next(tokens)
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u

        alive = (1 << n) - 1
        independent = 0

        changed = True
        while changed:
            changed = False
            for v in range(n):
                v_bit = 1 << v
                if not (alive & v_bit):
                    continue

                neighbors = adj[v] & alive
                degree = neighbors.bit_count()
                if degree == 0:
                    alive &= ~v_bit
                    independent += 1
                    changed = True
                elif degree == 1:
                    u_bit = neighbors & -neighbors
                    alive &= ~v_bit
                    alive &= ~u_bit
                    independent += 1
                    changed = True

        remaining = alive
        while remaining:
            seed = remaining & -remaining
            component = seed
            frontier = seed

            while frontier:
                bit = frontier & -frontier
                frontier ^= bit
                v = bit.bit_length() - 1
                new_vertices = adj[v] & alive & ~component
                component |= new_vertices
                frontier |= new_vertices

            remaining &= ~component
            best = 0

            def search(p, size):
                nonlocal best
                if not p:
                    if size > best:
                        best = size
                    return

                if size + p.bit_count() <= best:
                    return

                uncolored = p
                colors = 0
                last_bit = 0

                while uncolored:
                    candidates = uncolored
                    while candidates:
                        bit = candidates & -candidates
                        v = bit.bit_length() - 1
                        candidates = (candidates ^ bit) & adj[v]
                        uncolored ^= bit
                        last_bit = bit
                    colors += 1

                if size + colors <= best:
                    return

                v_bit = last_bit
                v = v_bit.bit_length() - 1
                search(p & ~(adj[v] | v_bit), size + 1)
                search(p & ~v_bit, size)

            search(component, 0)
            independent += best

        answers.append(n - independent)

    return answers


def main():
    filename = os.listdir("/input")[0]
    with open(os.path.join("/input", filename), "rb") as input_file:
        data = input_file.read()

    answers = solve(data)
    output = "".join(f"{answer}\n" for answer in answers)
    base = filename[:-3] if filename.endswith(".in") else filename
    with open(os.path.join("/output", base + ".out"), "w") as output_file:
        output_file.write(output)


if __name__ == "__main__":
    main()
