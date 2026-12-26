import os

_DELETE = b'0123456789\n'
_TO_SPACE = bytes(32 if 97 <= i <= 122 else i for i in range(256))
_LETTER = tuple(bytes((i,)) for i in range(256))
_RUNS = {
    str(c).encode(): tuple(
        _LETTER[i] * c if 97 <= i <= 122 else b'' for i in range(256)
    )
    for c in range(1, 14)
}


def main():
    env = os.environ
    indir = env.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = env.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(indir)[0]
    data = open(os.path.join(indir, name), 'rb').read()

    delete = _DELETE
    to_space = _TO_SPACE
    runs = _RUNS
    get = runs.get
    letter = _LETTER
    to_int = int

    letters = data.translate(None, delete)
    counts = data.translate(to_space).split()
    pieces = [
        row[l] if (row := get(t)) else letter[l] * to_int(t)
        for l, t in zip(letters, counts)
    ]
    pieces.append(b'\n')
    open(os.path.join(outdir, name[:-3] + '.out'), 'wb').write(b''.join(pieces))


main()
