"""在仓库根目录运行 python research/evidence/symmetry-lights.py；仅依赖标准库。
角度、频率、整权与 Bézout 对照均精确；复数坐标和胡氏矩只作浮点检验。
"""

from cmath import exp, phase
from itertools import combinations, product
from math import degrees, gcd, lcm, radians, dist
from pathlib import Path
import xml.etree.ElementTree as ET


def cyclic_gaps(places, modulus=360):
    x = sorted(i % modulus for i in places)
    return tuple(y - z for y, z in zip(x[1:] + [x[0]+modulus], x))


def same(a, b, modulus=360):
    x, y = cyclic_gaps(a, modulus), cyclic_gaps(b, modulus)
    return any(x == y[i:]+y[:i] for i in range(len(y)))


def ring(beta):
    return list(range(0, 360, 72)) + [beta+120*j for j in range(3)]


def hu_raw(z):
    # 原式 (61)–(62) 的实数多项式；用等权点和，不对尺度作归一化。
    def mu(p, q):
        return sum(t.real**p * t.imag**q for t in z)
    a, b, c = mu(2, 0), mu(0, 2), mu(1, 1)
    d, e = mu(3, 0)-3*mu(1, 2), 3*mu(2, 1)-mu(0, 3)
    f, g = mu(3, 0)+mu(1, 2), mu(2, 1)+mu(0, 3)
    return (a+b, (a-b)**2+4*c*c, d*d+e*e, f*f+g*g,
            d*f*(f*f-3*g*g)+e*g*(3*f*f-g*g),
            (a-b)*(f*f-g*g)+4*c*f*g,
            e*f*(f*f-3*g*g)-d*g*(3*f*f-g*g))


def lights():
    a, b, c = [0, 1, 4], [3, 4, 7], [0, 3, 4]
    assert same(a, b, 12) and not same(a, c, 12) and same([-i for i in a], c, 12)
    print('Hu table I: M-W distance', dist((5.7356, .0540), (5.6667, .1893)))
    p, q, r = map(ring, [90, 86, 78])
    assert not same(p, q) and not same(p, r) and same([-i for i in p], r)
    assert not same([-i for i in p], q)
    assert same(p, ring(90+24))
    for beta, expected in ((90, 90), (86, 150), (78, -90)):
        pts = ring(beta)
        z = [exp(1j*radians(h)) for h in pts]
        assert abs(sum(z)) < 1.e-10  # 已居中
        assert dist(hu_raw(z), (8, 0, 9, 0, 0, 0, 0)) < 1.e-10
        m = [sum(t**k for t in z) for k in range(9)]
        assert abs(m[2]) < 1.e-10
        inv = (m[5]/5)**3 * (m[3].conjugate()/3)**5
        assert abs(inv-exp(1j*radians(expected))) < 1.e-10
        print('beta', beta, 'gaps', cyclic_gaps(pts), 'arg', round(degrees(phase(inv))))
        # 旋转角可以不是 12 格中的任何一个；同时打乱点的次序。
        u = exp(.17j)
        rot = [sum((u*t)**k for t in reversed(z)) for k in range(9)]
        assert all(abs(rot[k]-u**k*m[k]) < 1.e-10 for k in range(9))
        assert abs(rot[3]**2*rot[5].conjugate()-u*m[3]**2*m[5].conjugate()) < 1.e-10
        # 从幂和算出 ∏(1−z_i t) 的系数，和两正多边形的乘积比较。
        coeffs = [1]
        for j in range(1, 9):
            coeffs.append(-sum(coeffs[j-k]*m[k] for k in range(1, j+1))/j)
        v = exp(3j*radians(beta))
        assert all(abs(x-y) < 1.e-10 for x, y in zip(coeffs, [1, 0, 0, -v, 0, -1, 0, 0, v]))
    root = ET.parse(Path(__file__).resolve().parent.parent/'figures'/'symmetry-dials.svg')
    ns = '{http://www.w3.org/1999/xlink}href'
    labels = {tag.get('id') for tag in root.iter()}
    assert all(tag.get(ns)[1:] in labels for tag in root.iter() if tag.get(ns))
    assert [tag.get('transform') for tag in root.iter() if tag.get(ns) == '#three'] == [
        'rotate(-90)', 'rotate(-86)', 'rotate(-78)']


def weights():
    # 对照两个独立角的频率：先用坐标构造、再筛不变项，不预设最小公倍数。
    reachable = {(0, 0)}
    for degree in range(1, 31):
        reachable |= {(a+u, b+v) for a, b in reachable for u, v in [(1,0),(-1,0),(0,1),(0,-1)]}
        survive = sorted((a,b) for a,b in reachable if a and a+b == 0 and a%5 == b%3 == 0)
        if degree < 30:
            assert not survive
    assert survive == [(-15, 15), (15, -15)]
    print('first nonzero weights: degree 30', survive)
    for n in range(5, 101):
        p, q = n//2+1, n-n//2-1
        assert p > q >= 2 and 2*lcm(p,q) >= p*q >= n*n/4-1
    # 6、10、15：统一缩放不影响零/非零。三个不同半径使全部 31 盏灯互异。
    rings = (6, 10, 15)
    def mk(k):
        return sum(n*r**k for r, n in enumerate(rings, 1) if k%n == 0)
    support = [k for k in range(1, 301) if mk(k)]
    assert gcd(*support) == 1 and all(gcd(i,j)>1 for i,j in combinations(support,2))
    assert mk(6)*mk(10)*mk(15) > 0 and 6+10-15 == 1
    print('first nonzero moments:', support[:9], 'gcd', gcd(*support))
    # 精确枚举相位分母为 12 的小模型。与穷举所有可能共同转角对照；
    # 若 kθ 已知是 1/12 的整倍数，则 θ 是 1/(12k) 的整倍数。
    for K in ((2, 4), (3, 5), (6, 10, 15), (4, 6, 10)):
        matched = 0
        for phases in product(range(12), repeat=len(K)):
            pairs = all((b*x-a*y) % (12*gcd(a,b)) == 0
                        for (a,x),(b,y) in combinations(zip(K, phases), 2))
            common = any(all((k*(phases[0]+12*j)-K[0]*w) % (12*K[0]) == 0
                             for k, w in zip(K, phases)) for j in range(K[0]))
            assert pairs == common
            matched += int(common)
        print('weights', K, 'compatible:', matched, '/', 12**len(K))


if __name__ == '__main__':
    lights()
    weights()
