"""离线精确展开：把 (x,y,z,a) 的指数四元组映到整数系数。"""

from collections import defaultdict


def term(key, c=1):
    # 比如 3241 表示 x^3 y^2 z^4 a；输入的各指数都只占一位。
    assert len(key) == 4
    return {tuple(map(int, key)): c}


def add(*terms):
    out = defaultdict(int)
    for p in terms:
        for power, coef in p.items():
            out[power] += coef
    return {k: v for k, v in out.items() if v}


def mul(p, q):
    return add(*({tuple(r+s for r, s in zip(i, j)): b*c}
                 for i, b in p.items() for j, c in q.items()))


def sq(p):
    return mul(p, p)


base = add(term('4200'), term('2400'), term('0060'))
M = add(base, term('2220', -3))
Ma = add(base, term('2221', -1))

# 路线里的三平方公式：(x²+y²) M₃。
parts = (add(term('3100'), term('1300'), term('1120', -2)),
         add(term('1210'), term('1030', -1)),
         add(term('2110'), term('0130', -1)))
assert mul(add(term('2000'), term('0200')), M) == add(*map(sq, parts))
print('three squares after multiplying M3 by x^2+y^2: OK')

# 按 Blekherman–Kozhasov–Reznick 刊本 §6 定理 6.3 后的公式重排。
# 两边先乘 2，避免 3/2；pair 内第一项减第二项，再平方。
pairs = [('5400', '3421'), ('4500', '4321'),
         ('4230', '2251'), ('2430', '2251'),
         ('1260', '3421'), ('2160', '4321'),
         ('2430', '4230'), ('4500', '2160'), ('5400', '1260')]
terms = [mul(term('0000', 3), sq(add(term(u), term(v, -1)))) for u, v in pairs]
for u, v in [('0090', '2251'), ('3600', '3421'), ('6300', '4321')]:
    terms.append(mul(term('0000', 2), sq(add(term(u), term(v, -2)))))
for u in ('1170', '3510', '5310'):
    terms.append(mul(term('0001', 2), sq(add(term(u), term('3331', -2)))))
terms.append(mul(add(term('0000', 30), term('0003', -26)), sq(term('3330'))))
target = mul(term('0000', 2), mul(sq(Ma), Ma))
assert len(terms) == 16 and add(*terms) == target
print('twice Ma^3: all 16 weighted squares agree as a polynomial in x,y,z,a;',
      len(target), 'nonzero monomials')
