#set page(width: 148mm, height: 210mm, margin: 17mm)
#set text(font: "Microsoft YaHei", size: 11pt, lang: "zh", fill: rgb("#21404b"))
#set par(leading: 0.85em)
#let accent = rgb("#14685f")
#text(fill: accent, size: 9pt)[散步笔记   /   01     ·     解答示范]
#v(5mm)
#text(size: 19pt, weight: "bold")[一条路装得下几个字母？]
#v(3mm)
#align(center, image("bridges.svg", width: 75%))
七座桥各走一次，连起点在内，只能写下八个字母。陆地可以重访，每次出现至多容纳一次进入和一次离开。

A 的五个桥端至少需要三个位置。B、C、D 各有三个桥端，分别至少需要两个位置。
#block(width: 100%, fill: rgb("#edf5f1"), inset: 8pt, radius: 4pt)[
$ ceil(5/2) + 3 ceil(3/2) = 9 > 8 $
]
所以，无论先走哪一座桥，位置都不够用。

#text(fill: accent, weight: "bold")[再想一步]　要排除所有走法，为什么知道每块地接多少座桥就够了？如果要保证能走完呢？
#v(1fr)
#text(size: 8pt)[据 Euler，E53，§§3–8 改写 · 非原文翻译]
