import os
from bisect import bisect_left


def lis_length(values):
    tails = []
    append, search = tails.append, bisect_left
    for x in values:
        if not tails or x > tails[-1]:
            append(x)
        else:
            tails[search(tails, x)] = x
    return len(tails)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    idx = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[idx]
        idx += 1
        answers.append(str(lis_length(nums[idx:idx + n])))
        idx += n
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
