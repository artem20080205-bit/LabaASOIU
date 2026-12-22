"""Асинхронное ожидание и параллельная обработка независимых задач."""

import asyncio
from concurrent.futures import ProcessPoolExecutor
from math import isqrt
from time import perf_counter


async def wait_for_record(record_id, delay):
    """Модель чтения записи из источника с задержкой."""
    await asyncio.sleep(delay)
    return record_id


async def read_sequential(delays):
    results = []
    for record_id, delay in enumerate(delays, start=1):
        results.append(await wait_for_record(record_id, delay))
    return results


async def read_concurrent(delays):
    return await asyncio.gather(*(
        wait_for_record(record_id, delay)
        for record_id, delay in enumerate(delays, start=1)
    ))


def count_primes(interval):
    """Количество простых чисел в полуинтервале [start, stop)."""
    start, stop = interval
    return sum(
        all(value % divisor for divisor in range(2, isqrt(value) + 1))
        for value in range(max(2, start), stop)
    )


def timed(operation, *args):
    start = perf_counter()
    result = operation(*args)
    return result, perf_counter() - start


def main():
    delays = (0.25, 0.30, 0.20, 0.15)
    sequential, t_seq = timed(asyncio.run, read_sequential(delays))
    concurrent, t_async = timed(asyncio.run, read_concurrent(delays))
    print(f"Последовательное чтение: {sequential}, {t_seq:.3f} с")
    print(f"Асинхронное чтение:      {concurrent}, {t_async:.3f} с")
    if sequential != concurrent:
        raise RuntimeError("Результаты чтения различаются")

    intervals = [(start, start + 50_000)
                 for start in range(0, 200_000, 50_000)]
    sequential, t_seq = timed(lambda: list(map(count_primes, intervals)))
    start = perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        parallel = list(pool.map(count_primes, intervals))
    t_parallel = perf_counter() - start
    print(f"Один процесс:    {sequential}, {t_seq:.3f} с")
    print(f"Четыре процесса: {parallel}, {t_parallel:.3f} с")
    if sequential != parallel or sum(parallel) != 17_984:
        raise RuntimeError("Ошибка подсчёта простых чисел")
    print(f"Всего простых чисел до 200000: {sum(parallel)}")


if __name__ == "__main__":
    main()
