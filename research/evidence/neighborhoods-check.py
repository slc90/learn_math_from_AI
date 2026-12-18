"""离线演算有限步骤；不可数性和收敛仍需正文的全称论证。"""

from itertools import product


# 每个四位地址清单（允许重复）都漏了一项。第 j 位按最低位起算。
trials = 0
for row in product(range(16), repeat=4):
    miss = sum((1 - ((word >> j) & 1)) << j for j, word in enumerate(row))
    assert miss not in row
    trials += 1
print('four entries, four bits:', trials)


# 真正的无限地址可用有限特征集表示：第 i 个地址仅第 i 位为一。
# 以下地址只抽取了单位向量和全零地址，并未枚举整个不可数灯盘。
def address(i):
    return frozenset([i])


hidden = frozenset()
steps = 8
pairs = [(address(2*n), address(2*n+1)) for n in range(steps)]
screen = set().union(*pairs)


def detector(zeros):
    return any(a in zeros and b not in zeros for a, b in pairs)


def faults(zeros, test):
    return [j for j, row in enumerate(zeros) if row & test]


# 目标全亮；每一项只记录熄灭地址；检测器由各对中“前暗后亮”触发。
samples = [{a, hidden} for a, b in pairs]
fixed = [row & screen for row in samples]
for before, after in zip(samples, fixed):
    assert detector(before) and detector(after)
    assert before & screen == after & screen

test = {hidden, address(0), address(4)}
print('failed rounds (zero-based):', faults(samples, test), '=>', faults(fixed, test))
assert faults(samples, test) == list(range(steps))
assert faults(fixed, test) == [0, 2]

# 穷查这 17 个地址上的每张检查单；修补后各轮的暗灯必须互不重复。
sites = [hidden] + [address(j) for j in range(2*steps)]
for mask in range(1 << len(sites)):
    test = {i for j, i in enumerate(sites) if (mask >> j) & 1}
    assert len(faults(fixed, test)) <= len(test)
print('post-reset finite tests:', 1 << len(sites))
