"""AMNH B/8713. Re-add published place values; no inference from photographs.

Locke 1912, American Anthropologist 14(2), p. 331 (see ../cases/archive-cords.md).
Four positions, high to low. '-' = blank in Locke, None = fragmentary cord.
The assigned zero for an entirely blank cord is an arithmetic assumption only.
"""

first = {
    'a': (['----', '--1-', '---6', '---1'], '--17'),
    'b': (['-15-', '-641', '-636', '--9-'], '1417'),
    'c': (['-134', '-365', '-25-', '--65'], '-8-5'),
    'd': (['--86', '-319', '-168', '--36'], '-612'),
    'e': (['--17', '--6-', None, '--11'], '-135'),
    'f': (['--89', '-258', '-273', '--38'], '-658'),
}
parenthesized = {'c': ['-134', '-366', '-25-', '--55'],
                 'd': ['--87', '-319', '-169', '--37']}


def digits(cord):
    assert len(cord) == 4
    return tuple(0 if c == '-' else int(c) for c in cord)


def value(cord):
    return int(cord.replace('-', '0'))


def columns(cords):
    return tuple(map(sum, zip(*map(digits, cords))))


def readd(cords):
    # Decimal carries, independently checked against direct addition.
    carry, answer = 0, ''
    for col in reversed(columns(cords)):
        carry, digit = divmod(col + carry, 10)
        answer = str(digit) + answer
    total = int(str(carry) + answer)
    assert total == sum(map(value, cords))
    return total


if __name__ == '__main__':
    balances = {}
    for label, (cords, top) in first.items():
        if None in cords:
            known = readd([c for c in cords if c is not None])
            print(label, 'partial', known, 'gap if additive', value(top) - known)
            assert known == 88 and value(top) - known == 47
            continue
        total = readd(cords)
        revised = readd(parenthesized.get(label, cords))
        balances[label] = (total - value(top), revised - value(top))
        print(label, 'columns', columns(cords), 'first', total,
              'with parentheses', revised, 'top', value(top),
              'differences', total - value(top), revised - value(top))
    assert balances == {'a': (0, 0), 'b': (100, 100), 'c': (9, 0),
                        'd': (-3, 0), 'f': (0, 0)}
    print('exact matches, first vs parentheses:',
          [sum(gap == 0 for gap in col) for col in zip(*balances.values())],
          'of', len(balances))
    assert columns(first['b'][0]) == (0, 13, 21, 7)  # print: -, 13, 21, 17
    assert columns(first['f'][0]) == (0, 4, 23, 28)
    assert (sum(columns(first['f'][0])), sum(digits(first['f'][1]))) == (55, 19)
    # Khipu Field Guide KH0405: Sum Top Cords, rows 96 and 98 only.
    for label, displayed in [('f', [38, 273, 258, 89]), ('c', [56, 250, 365, 134])]:
        other = list(map(value, parenthesized.get(label, first[label][0])))
        delta = [x-y for x, y in zip(reversed(displayed), other)]
        print(label, 'KFG sum', sum(displayed), 'differences in Locke order', delta)
        assert sum(displayed) == value(first[label][1]) and sum(delta) == 0
        assert (delta == [0, 0, 0, 0]) == (label == 'f')
