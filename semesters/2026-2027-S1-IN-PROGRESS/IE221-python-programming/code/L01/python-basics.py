"""Ví dụ tự đặt cho L01; chạy với Python 3, không cần thư viện ngoài."""

import argparse
import keyword


def translation():
    source = "result = 7 / 2"
    code = compile(source, "<vi-du>", "exec")
    namespace = {}
    exec(code, namespace)
    print(type(code).__name__)
    print(namespace["result"])


def python3():
    print("Việt Nam")
    print(7 / 2)
    print(7 // 2)


def notebook():
    namespace = {}
    for cell in ["x = 1", "y = x + 1", "x = 10"]:
        exec(cell, namespace)
    print(namespace["x"], namespace["y"])
    exec("y = x + 1", namespace)
    print(namespace["x"], namespace["y"])
    try:
        exec("print(x)", {})
    except NameError:
        print("NameError")


def binding():
    value = 7
    alias = value
    value = "bảy"
    print(type(value).__name__, type(alias).__name__)
    del value
    print(alias)
    try:
        print(value)
    except NameError:
        print("NameError")


def identifiers():
    for name in ["score", "Score", "2score", "for", "score_2"]:
        valid = name.isidentifier() and not keyword.iskeyword(name)
        print(name, valid)


def builtins():
    value = "7"
    print("Điểm:", value)
    print(type(value).__name__)
    print("A", "B")
    print("A" + "B")
    try:
        print("Điểm: " + 7)
    except TypeError:
        print("TypeError")


def blocks():
    x = 1
    if x > 0:
        print("Dương")
        print("Trong khối")
    print("Ngoài khối")
    bad_source = "if True:\nprint('thiếu thụt lề')\n"
    try:
        compile(bad_source, "<sai-indent>", "exec")
    except IndentationError:
        print("IndentationError")


DEMOS = {
    "translation": translation,
    "python3": python3,
    "notebook": notebook,
    "binding": binding,
    "identifiers": identifiers,
    "builtins": builtins,
    "blocks": blocks,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", choices=[*DEMOS, "all"], default="all")
    args = parser.parse_args()
    if args.demo == "all":
        for name, demo in DEMOS.items():
            print("[{}]".format(name))
            demo()
    else:
        DEMOS[args.demo]()
