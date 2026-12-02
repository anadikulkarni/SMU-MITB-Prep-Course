def show(*args, **kwargs):
    print(f"args: {args}")
    print(f"kwargs: {kwargs}")

if __name__ == '__main__':
    inp = input()
    eval(f"show({inp})")