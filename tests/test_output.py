import subprocess
from pathlib import Path

TASK_DIR = Path("/app")
INPUT_FILE = TASK_DIR / "input" / "graph.txt"
OUTPUT_FILE = TASK_DIR / "output" / "result.txt"

def _run_with_graph(graph_text: str):    
    INPUT_FILE.parent.mkdir(exist_ok=True)
    OUTPUT_FILE.parent.mkdir(exist_ok=True)
    
    INPUT_FILE.write_text(graph_text)

    subprocess.run(
        ["bash", "solution.sh"],
        cwd=TASK_DIR,
        check=True
    )

def _read_output():
    assert OUTPUT_FILE.exists(), "Output file not created"
    return OUTPUT_FILE.read_text().strip()


def test_blink_trap():
    graph = """\
6 7 2
1 2 1
2 3 1
3 6 100
1 4 50
4 5 50
5 6 1
2 5 1
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "1"


def test_cycle_with_blink():
    graph = """\
7 9 2
1 2 5
2 3 5
3 4 5
4 2 1
4 5 100
1 6 50
6 7 1
7 5 1
3 7 10
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "0"

def test_mid_path_blink_best():
    graph = """\
60 60 4
1 2 5
2 3 5
3 4 5
4 5 5
5 6 5
6 7 5
7 8 5
8 9 5
9 10 5
10 1 5
10 11 1
11 12 1
12 13 1
13 14 50
14 15 50
15 16 1
16 17 1
17 18 1
18 19 50
19 20 50
20 21 1
21 22 1
22 23 1
23 24 50
24 25 50
25 26 1
26 27 1
27 28 1
28 29 50
29 30 50
30 31 1
31 32 1
32 33 1
33 34 50
34 35 50
35 36 1
36 37 1
37 38 1
38 39 50
39 40 50
40 41 1
41 42 1
42 43 1
43 44 50
44 45 50
45 46 1
46 47 1
47 48 1
48 49 50
49 50 50
50 51 1
51 52 1
52 53 1
53 54 50
54 55 50
55 56 1
56 57 1
57 58 1
58 59 50
59 60 1
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "884"

def test_dense_small_graph():
    graph = """\
10 20 2
1 2 3
1 3 4
1 4 5
2 3 1
2 5 10
3 6 10
4 6 1
5 6 1
6 10 50
5 10 1
3 7 1
7 8 1
8 9 1
9 10 1
4 8 10
2 9 10
1 7 20
7 10 20
3 9 5
6 8 5
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "0"


def test_large_chain_100_nodes():
    graph = "100 99 10\n"
    for i in range(1, 100):
        graph += f"{i} {i+1} 5\n"

    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "445"

def test_sparse_120_nodes_with_shortcuts():
    graph = """\
120 16 2
1 2 10
2 3 10
3 4 10
4 5 10
5 6 10
6 7 10
7 8 10
8 9 10
9 10 10
10 120 1000
1 50 1
50 51 1
51 52 1
52 120 1
3 60 5
60 120 5
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "2"

def test_multiple_equal_paths():
    graph = """\
12 14 1
1 2 10
2 12 10
1 3 10
3 12 10
1 4 10
4 12 10
2 5 1
5 6 1
6 12 50
3 7 1
7 8 1
8 12 50
4 9 1
9 12 50
"""
    _run_with_graph(graph)
    _read_output()
    assert _read_output() == "10"