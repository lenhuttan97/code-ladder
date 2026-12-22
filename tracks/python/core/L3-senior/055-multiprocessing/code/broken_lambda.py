import multiprocessing

if __name__ == "__main__":
    with multiprocessing.Pool(2) as pool:
        try:
            pool.map(lambda n: n * 2, [1, 2])
        except Exception as error:
            print(type(error).__name__ + ":", str(error).split(" at 0x")[0])
