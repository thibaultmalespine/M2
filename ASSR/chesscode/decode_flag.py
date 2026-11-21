from tree_sitter import Language, Parser, Node
import tree_sitter_pgn as ts_pgn
from Crypto.Cipher import AES
import hashlib
from base64 import b64decode

PGN_LANGUAGE = Language(ts_pgn.language())
PARSER = Parser(PGN_LANGUAGE)

global text_md5
def main() -> None:
    global text_md5
    text_md5 = ""
    with open('game.txt', 'rb') as file:
        tree = PARSER.parse(file.read())
        def traverse_tree(node: Node):
            global text_md5
            for n in node.children:
                if n.type == "san_move":
                    #print(n.text.decode("ascii"), end="")
                    text_md5 += n.text.decode("ascii")
                elif n.type == "inline_comment_text":
                    #print(n.text.decode("ascii"))
                    key = bytes.fromhex(hashlib.md5(text_md5.encode()).hexdigest())
                    cipher = AES.new(key, AES.MODE_ECB)
                    txt = cipher.decrypt(b64decode(n.text))
                    print(txt)
                else:
                    traverse_tree(n)
        traverse_tree(tree.root_node)

    key = bytes.fromhex(hashlib.md5(text_md5.encode()).hexdigest())
    print(text_md5)
    print(hashlib.md5(text_md5.encode()).hexdigest())
    cipher = AES.new(key, AES.MODE_ECB)

    flag = cipher.decrypt(b64decode("wplUMVjgR/Yx06CtUPrPNBuFWlgEmrF5K+TSzbWnkTY=")).decode()
    print("FLAG = "+flag)
    


if __name__ == '__main__':
    main()
