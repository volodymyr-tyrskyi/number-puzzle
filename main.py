import sys
from collections import defaultdict

PATH = "file_test.txt"


def read_fragments(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        raw_fragments = f.read().split()
    return filter_valid_fragments(raw_fragments)


def filter_valid_fragments(fragments: list[str]) -> list[str]:
    return [
        token
        for token in fragments
        if token.isascii() and token.isdigit() and len(token) >= 2
    ]


def convert_to_multigraph(fragments: list[str]) -> dict[str, list[tuple[str, int]]]:
    mgraph: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for i, part in enumerate(fragments):
        start, end = part[:2], part[-2:]
        mgraph[start].append((end, i))
        # the end vertex must also be in the graph, even if it has no outgoing edges
        mgraph[end]

    return mgraph


def get_out_degree(mgraph: dict[str, list[tuple[str, int]]]) -> dict[str, int]:
    return {u: len(v) for u, v in mgraph.items()}


def get_in_degree(mgraph: dict[str, list[tuple[str, int]]]) -> dict[str, int]:
    in_degree = {u: 0 for u in mgraph}
    for u in mgraph.values():
        for end, _ in u:
            in_degree[end] += 1
    return in_degree


def check_for_euler(mgraph: dict[str, list[tuple[str, int]]]) -> bool:
    out_degree = get_out_degree(mgraph)
    in_degree = get_in_degree(mgraph)

    start_count = 0
    end_count = 0

    for vertex in mgraph:
        difference = out_degree[vertex] - in_degree[vertex]
        if difference == 1:
            start_count += 1
        elif difference == -1:
            end_count += 1
        elif difference != 0:
            return False
    return (start_count == 1 and end_count == 1) or (
        start_count == 0 and end_count == 0
    )


def hierholzers_algorithm(mgraph: dict[str, list[tuple[str, int]]]) -> list[int]:
    in_degree = get_in_degree(mgraph)
    total_edges = sum(len(edges) for edges in mgraph.values())
    if not total_edges:
        return []
    local_graph = {v: list(edges) for v, edges in mgraph.items()}
    start = next(
        (v for v in mgraph if len(mgraph[v]) - in_degree[v] == 1),
        next(v for v in mgraph if mgraph[v]),
    )

    node_stack = [start]
    edge_stack: list[
        int
    ] = []  # ids of the edges used to reach the corresponding vertices
    path_ids: list[int] = []

    while node_stack:
        v = node_stack[-1]

        if local_graph[v]:
            u, edge_id = local_graph[v].pop()
            node_stack.append(u)
            edge_stack.append(edge_id)
        else:
            node_stack.pop()
            if edge_stack:
                path_ids.append(edge_stack.pop())

    # on return, also check graph connectivity by the path length
    return path_ids[::-1] if len(path_ids) == total_edges else []


def find_longest_path(mgraph: dict[str, list[tuple[str, int]]]) -> list[int]:
    in_degree = get_in_degree(mgraph)
    total_edge: int = sum(len(edge) for edge in mgraph.values())
    best_path: list[int] = []
    current_path: list[int] = []
    used: set[int] = set()
    vertices = sorted(mgraph, key=lambda v: len(mgraph[v]))
    visited = set()

    def dfs(vertex: str):
        nonlocal best_path
        visited.add(vertex)

        if len(best_path) < len(current_path):
            best_path = current_path.copy()

        # pruning
        if len(best_path) == total_edge:
            return

        for end, edge_id in mgraph[vertex]:
            if edge_id in used:
                continue
            used.add(edge_id)
            current_path.append(edge_id)

            dfs(end)

            # backtracking
            current_path.pop()
            used.remove(edge_id)

    # first start from vertices with more outgoing than incoming edges:
    # an open longest chain can only begin at such a vertex
    for start in vertices:
        if len(mgraph[start]) > in_degree[start]:
            dfs(start)
    # second pass: vertices the first loop did not reach
    for start in vertices:
        if mgraph[start] and start not in visited:
            dfs(start)

    return best_path


def convert_to_fragments(fragments: list[str], edges_id: list[int]) -> list[str]:
    path: list[str] = []
    for i in edges_id:
        path.append(fragments[i])

    return path


def join_fragments(path: list[str]) -> str:
    if not path:
        return ""
    return path[0] + "".join(part[2:] for part in path[1:])


# general solution: DFS or Hierholzer
def solve(fragments: list[str]) -> list[str]:
    multi_graph = convert_to_multigraph(fragments)
    if not multi_graph:
        print("Failed to convert the data into a graph.")
        return []

    path = hierholzers_algorithm(multi_graph) if check_for_euler(multi_graph) else []
    if not path:
        path = find_longest_path(multi_graph)
    return convert_to_fragments(fragments, path)


def main() -> None:
    file_path = sys.argv[1] if len(sys.argv) > 1 else PATH

    try:
        fragments = read_fragments(file_path)
    except FileNotFoundError:
        print(f"File {file_path} not found")
        return
    except (OSError, UnicodeDecodeError) as error:
        print(f"Could not read file {file_path}: {error}")
        return

    if not fragments:
        print("The file contains no fragments")
    # recursion depth will not exceed the number of fragments
    sys.setrecursionlimit(len(fragments) + 1000)
    path = solve(fragments)
    if not path:
        return
    print(len(path))
    print("Answer:", join_fragments(path))


if __name__ == "__main__":
    main()
