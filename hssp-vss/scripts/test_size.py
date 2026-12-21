from size import *
raw=(Path(__file__).resolve().parents[1]/'references/example.txt').read_text()
assert table(parse(raw))[-1]==['L','34','35','<90','<74']
for a,b in [(0,4),(0,5),(1,5)]:
 r='SIZE '+' '.join(order[a:b])+'\nA NGANG NGỰC '+'-'.join(map(str,range(28+a,28+b)))+'\nB DÀI ÁO '+'-'.join(map(str,range(41+a,41+b)))
 assert len(table(parse(r)))==b-a+1
for x in [raw.replace('66-70-74','68-72-68'),raw.replace('30-32-34','30-32-34-36')]:
 try:parse(x)
 except ValueError:pass
 else:raise AssertionError
d=parse('A DÀI ÁO NGOÀI 34-35-36\nB NGANG NGỰC 30-32-34\nNGANG EO 24-26-28')
assert table(d)[1][1:3]==['34','30']
assert len(suggest(d,'Rib cotton','NEW'))==15
assert not suggest(d,'','NEW')
assert not suggest(parse(raw),'Rib cotton','NEW')
print('OK')
assert not parse(raw)['alerts']
assert not parse(raw.replace('82-86-90','82-87-92'))['alerts']
assert len(parse(raw.replace('70-74','71-75'))['alerts'])==1
assert len(parse(raw.replace('82-86-90','82-88-92'))['alerts'])==1
assert table(parse(raw))[3]==['L','34','35','<90','<74']
