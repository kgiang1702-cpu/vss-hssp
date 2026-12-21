import sys
a,b=divmod(int(sys.argv[1][1:].replace('.',''))+1,10)
print(f'v{a}.{b}')
