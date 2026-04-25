import argparse

def build_parser():
    parser = argparse.ArgumentParser(prog="passman")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("init")
    sub.add_parser("list")

    add = sub.add_parser("add")
    add.add_argument("name")

    get = sub.add_parser("get")
    get.add_argument("name")

    delete = sub.add_parser("delete")
    delete.add_argument("name")

    return parser

def parse_args():
    parser = build_parser()
    return parser.parse_args()

