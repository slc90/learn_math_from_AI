"""真空盒子：从度规的局部导数直接缩并曲率；仅用标准库和有理数。"""

from fractions import Fraction as F
from itertools import product


def triple(a, b, c, n=1):
    return tuple(F(x, n) for x in (a, b, c))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def jet(p, s=0, twist=True):
    """t=1, x=0 处的 g 对角、所有一阶和二阶导数，0,1,2,3 指 t,x,y,z。

    f=1+s² t^(4p3)，空间三项为 t^(2p1)f dx², t^(2p2)f dy²,
    t^(2p3)/f (dz+b x dy)²。s=0 退回幂律盒；关掉扭转可作对照。
    """
    h, k, l = (2*x for x in p)
    b = 2*l*s if twist else F(0)
    f, df, ddf = 1+F(s)**2, s*s*2*l, s*s*2*l*(2*l-1)
    z = 1/f
    dz = (l-df*z)/f
    ddz = (l*(l-1)-ddf*z-2*df*dz)/f
    g = (-f, f, f, z)
    # d[i,j,k] = ∂_k g_ij，dd[i,j,k,m] = ∂_m ∂_k g_ij。
    d = {(0, 0, 0): -df, (3, 3, 0): dz}
    dd = {(0, 0, 0, 0): -ddf, (3, 3, 0, 0): ddz, (2, 2, 1, 1): 2*b*b*z}
    for i, power in enumerate((h, k), 1):
        d[i, i, 0] = power*f + df
        dd[i, i, 0, 0] = power*(power-1)*f + 2*power*df + ddf
    for i, j in ((2, 3), (3, 2)):
        d[i, j, 1] = b*z
        dd[i, j, 0, 1] = dd[i, j, 1, 0] = b*dz
    return g, d, dd


def curvature(g, d, dd):
    """度规只需在取值点对角；不能把非对角元的导数一并抹去。"""
    axes = range(4)
    inv = [1/value for value in g]

    def gamma(a, i, j):  # 第一类 Christoffel 符号，首指标未抬高
        return F(d.get((a, j, i), 0) + d.get((a, i, j), 0) - d.get((i, j, a), 0), 2)

    def second(a, b, i, j):
        return dd.get((a, b, i, j), 0)

    lower = {(a, i, j): gamma(a, i, j) for a, i, j in product(axes, repeat=3)}
    tensor = {}
    for a, b, c, e in product(axes, repeat=4):
        linear = (second(a, e, b, c) + second(b, c, a, e)
                  - second(a, c, b, e) - second(b, e, a, c))
        quadratic = sum(inv[i]*(lower[i, a, e]*lower[i, b, c]
                                - lower[i, a, c]*lower[i, b, e]) for i in axes)
        tensor[a, b, c, e] = F(linear, 2) + quadratic
    ric = {(b, e): sum(inv[a]*tensor[a, b, a, e] for a in axes)
           for b, e in product(axes, repeat=2)}
    scalar = sum(inv[a]*ric[a, a] for a in axes)
    squared = sum(x*x*inv[a]*inv[b]*inv[c]*inv[e]
                  for (a, b, c, e), x in tensor.items())
    return ric, ric[0, 0]-g[0]*scalar/2, squared


def run():
    equal = triple(1, 1, 1, 3)
    curved = triple(2, 2, -1, 3)
    flat = triple(1, 0, 0)
    other = triple(6, 3, -2, 7)
    zero = triple(0, 0, 0)
    for p in (equal, curved, flat, other, zero, triple(2, 0, 0)):
        ric, g00, squared = curvature(*jet(p))
        total, norm2 = sum(p), dot(p, p)
        expected = (total-norm2,) + tuple(x*(total-1) for x in p)
        assert all(value == (expected[i] if i == j else 0)
                   for (i, j), value in ric.items())
        assert g00 == (total**2-norm2)/2
        assert (not any(ric.values())) == (p in (curved, flat, other, zero))
        if p == curved:
            assert squared == F(64, 27)
        if p in (flat, zero):
            assert squared == 0
        print('p =', ','.join(map(str, p)), 'Ric_tt =', ric[0, 0], 'G_tt =', g00, 'K =', squared)

    # Petersen v1 p.5：两条不同的自检，一条检查切线，一条检查二次项递推。
    a, b, c = other
    printed = (c-b, b-a, a-c)
    tangent = (b-c, c-a, a-b)
    assert sum(printed) == sum(tangent) == 0
    assert dot(other, printed) == F(-55, 49) and dot(other, tangent) == 0
    denominator = lambda i, j: (2*(1-i)+c-j)**2-(c-j)**2
    assert denominator(a, b) == F(-16, 49) and denominator(b, a) == F(-64, 49)
    print('tangent tests =', dot(other, printed), dot(other, tangent),
          '; a22 =', 1/denominator(a, b), 'vs', 1/denominator(b, a))

    # 注 1.9 的有限点复核。s≠0 时只改尺度而丢掉交叉项，不再是真空。
    for s in (F(1, 2), F(1), F(-2)):
        ric, g00, _ = curvature(*jet(other, s))
        assert not any(ric.values()) and g00 == 0
        _, wrong, _ = curvature(*jet(other, s, twist=False))
        assert wrong == 4*c*c*s*s/(1+s*s)**2
        print('s =', s, 'Ric = 0; untwisted G_tt =', wrong)
    changed = tuple(x/(1+2*c) for x in (a+2*c, b+2*c, -c))
    assert changed == triple(2, -1, 2, 3)
    assert sum(changed) == dot(changed, changed) == 1


if __name__ == '__main__':
    run()
