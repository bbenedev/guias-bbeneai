n = (x * 2 for x in range(4))
try: print(n[2])
except TypeError as e: print(e)
