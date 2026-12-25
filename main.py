# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--goals", type=int, nargs="+", required=True)
# parser.add_argument("--exact", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
