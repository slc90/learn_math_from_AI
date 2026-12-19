"""Two library rooms. Replay exact geometry, then check published aggregates only.

No participant records. Default: read-only. --draw regenerates just the three SVGs.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
from xml.etree import ElementTree as ET


COUNTS = (60, 80, 40, 50)
X = (135, 229, 375, 469)
TOP, BOTTOM, LIMIT = 66, 336, 90


def chart(start, labels):
    scale = F(BOTTOM - TOP, LIMIT - start)

    def y(value):
        return BOTTOM - scale * (value - start)

    def text(x, baseline, s, size=18, weight=400, color='#263d4a', anchor='middle'):
        return (f'<text x="{x}" y="{baseline}" font-size="{size}" font-weight="{weight}" '
                f'fill="{color}" text-anchor="{anchor}">{s}</text>')

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="570" height="424" viewBox="0 0 570 424" role="img" aria-labelledby="t d">',
        '<title id="t">两间阅览室的每周外借量</title>',
        f'<desc id="d">纵轴从 {start} 到 90 册，每格 10 册。海棠室上周 60、本周 80；青松室上周 40、本周 50。</desc>',
        '<rect x="1" y="1" width="568" height="422" rx="16" fill="#fffdf8" stroke="#d7dfdf"/>',
        '<g font-family="Arial, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',
        text(26, 36, '每周借出册数', 21, 700, anchor='start'),
    ]
    for v in range(start, LIMIT + 1, 10):
        parts.append(f'<path d="M66 {y(v)}H539" fill="none" stroke="#cdd8db"/>')
        parts.append(text(54, y(v) + 6, v, anchor='end'))
    for i, (x, v) in enumerate(zip(X, COUNTS)):
        color = ('#6489a4', '#15555a')[i % 2]
        parts.append(f'<rect id="bar{i}" x="{x-34}" y="{y(v)}" width="68" height="{BOTTOM-y(v)}" fill="{color}"/>')
        parts.append(text(x, 364, ('上周', '本周')[i % 2]))
        if labels:
            parts.append(text(x, y(v) - 9, v, 20, 700))
    parts.extend(['<path d="M66 66V336H539" stroke="#49616b" stroke-width="1.5" fill="none"/>',
                  '<path d="M101 377H263M341 377H503" stroke="#a7bcbf"/>',
                  text(182, 404, '海棠室', 20, 700), text(422, 404, '青松室', 20, 700),
                  '</g>', '</svg>'])
    return '\n'.join(parts) + '\n'


def rates(t, last=50):
    return F(20, 60-t), F(last-40, 40-t)


def geometry():
    assert rates(0) == (F(1, 3), F(1, 4))
    assert rates(20) == (F(1, 2), F(1, 2))
    assert rates(30) == (F(2, 3), 1)
    for t in range(40):
        a, b = rates(t)
        assert (a-b)*(60-t)*(40-t) == 10*(20-t)
        c, d = rates(t, 55)
        assert c < d
    assert [i for i, v in enumerate(COUNTS) if 50 <= v <= 60] == [0, 3]
    # McKinley & Ottley, §4.1.3: pad each end by a quarter of the data range.
    low, high = min(COUNTS), max(COUNTS)
    pad = F(high-low, 4)
    assert (low-pad, high+pad) == (30, LIMIT)
    print('visible growth:', *(rates(t) for t in (0, 20, 30)))
    for name, start, labels in [('cut', 30, False), ('full', 0, False), ('labels', 30, True)]:
        path = Path(__file__).with_name(f'scales-{name}.svg')
        src = chart(start, labels)
        if sys.argv[1:] == ['--draw']:
            path.write_bytes(src.encode('utf-8'))
        actual = path.read_text(encoding='utf-8')
        assert actual == src, path
        bars = [e for e in ET.fromstring(actual).iter() if e.get('id', '').startswith('bar')]
        heights = [int(e.get('height')) for e in bars]
        assert heights == ([180, 240, 120, 150] if not start else [135, 225, 45, 90])
        assert all(int(e.get('y')) + h == BOTTOM for h, e in zip(heights, bars))
        print(name, heights)


def aggregates():
    # Yang et al. Study 3: scores and Table 1, coefficients in hundredths of a point.
    assert round(100 * F(100, 119), 1) == 84
    assert F(456-386, 100) == F(7, 10)
    means = [[404 + 79*t - 32*w - 16*t*w for t in (0, 1)] for w in (0, 1)]
    assert means == [[404, 483], [372, 435]]
    diffs = [y-x for x, y in means]
    assert diffs == [79, 63] and diffs[1]-diffs[0] == -16
    print('Yang: above control 100/119; model, hundredths:', means, diffs)
    # Long & Kay, §§4.3-4.4 and 5.3. Contrasts from rounded posterior means only.
    assert 136-11-1-2 == 122
    assert 2 * (2*3 + 2*2) * 2 == 40
    assert F('-12.5') - F('2.89') == F('-15.39')
    print('Long: compare ratios, reversed minus preserved, about -15.39 pp')
    # McKinley & Ottley, §5.1.2; 71.87 and 79.52 degrees Fahrenheit.
    lo, hi = F('71.87'), F('79.52')
    base = lo - (hi-lo)/4
    assert (lo-base)/(hi-base) == F(1, 5)
    assert round((hi-lo)/hi, 3) == F('.096')
    assert round((hi-lo)/(hi-32), 3) == F('.161')
    print('relative data range, Fahrenheit vs Celsius:', float((hi-lo)/hi), float((hi-lo)/(hi-32)))
    # Table 4: one within-person binary factor and its interaction with task.
    # df_error/df_effect = n-1 here, also after the same GG factor on both df.
    n = 80-18
    for f, reported in [(2.28, .036), (39.84, .395)]:
        partial = f/(f+n-1)
        assert round(partial, 3) == reported
        print('McKinley: partial eta squared', partial)


if __name__ == '__main__':
    geometry()
    aggregates()
