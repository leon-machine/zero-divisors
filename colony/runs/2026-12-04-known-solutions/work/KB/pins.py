exec(open("r6.py").read().split("# KB-c")[0])
# values to pin
l = (2, 1, -1, 3); p = (1, 0, 4, -2); h = (3, 3, 1, 1)
print("sigR scalar", sigR(p, l).get((), 0), "lamR scalar", lamR(vadd(p,h), p, h, l).get((),0))
print(sigR(p,l))
