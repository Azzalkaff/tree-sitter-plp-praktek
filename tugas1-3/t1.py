import tree_sitter_python as tspython
from tree_sitter import Language, Parser

parser = Parser(Language(tspython.language()))



# 1. Pemanasan
kode = b"x = 1\n"

# 2. Fungsi
#kode = b"def sapa(nama):\n    return 'halo ' + nama\n"

# 3. if / else
#kode = b"if x > 0:\n    print('positif')\nelse:\n    print('bukan positif')\n"

# 4. Kelas dengan satu method
#kode = b"class Hewan:\n    def suara(self):\n        return '...'\n"

# 5. Kode rusak (titik dua setelah def dihapus)
#kode = b"def sapa(nama)\n    return nama\n"

tree = parser.parse(kode)

print(kode.decode())
print(tree.root_node)
print("Ada error?", tree.root_node.has_error)

# Node anonim vs bernama
for c in tree.root_node.children[0].children:
    print(c.type, "bernama" if c.is_named else "anonim")