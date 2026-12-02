def read_numbers(lines):
    for line in lines:
        try:
            values = [float(x) for x in line.split()]
        except ValueError:
            continue
        yield values

def main():
    n = int(input())
    lines = (input() for _ in range(n))
    for e in read_numbers(lines):
        print(" ".join(map(str, e)))

if __name__ == '__main__':
    main()