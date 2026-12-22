import multiprocessing

results = []


def work(n):
    results.append(n * n)
    return len(results)


if __name__ == "__main__":
    process = multiprocessing.Process(target=work, args=(5,))
    process.start()
    process.join()
    print("exit code:", process.exitcode, "| list in the main process:", results)
