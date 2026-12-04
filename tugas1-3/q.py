import sys
import tree_sitter_python as tspython
from tree_sitter import Language, Parser, Query, QueryCursor

PY = Language(tspython.language())
parser = Parser(PY)

kode = open(sys.argv[1], "rb").read()
pola = open(sys.argv[2]).read()
tree = parser.parse(kode)

query = Query(PY, pola)
jumlah = 0

for _, cap in QueryCursor(query).matches(tree.root_node):
    jumlah += 1
    for nama, nodes in cap.items():
        for n in nodes:
            baris = n.start_point[0] + 1
            teks = n.text.decode()
            if nama == "params":
                print(f"baris {baris}: @{nama} = {teks} -> {n.named_child_count} parameter")
            else:
                print(f"baris {baris}: @{nama} = {teks}")
    print("-")

print("total cocok:", jumlah)