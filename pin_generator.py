C,E=range,ord
def generate_pin(owner):
	A=[E(A)for A in owner]
	for _ in C(0b100000):B=A[0b10:]+A[:0b10];D=[B[A]^B[A+0b1]for A in C(len(A)-0b1)]+[B[-0b1]];A=[(A+0b1111011)%0b100000000 for A in D]
	return'-'.join(str(A).zfill(0b11)for A in A)

owner = input("Enter your name to get your personal PIN: ")
print(f'''Your personal PIN is: {generate_pin(owner)}''')