import time
import threading
import multiprocessing
import asyncio
import random

def process_order(order_id):
    print(f"  Заказ {order_id}: начал обработку")
    time.sleep(random.uniform(1, 2))
    total = 0
    for i in range(300000):
        total += i * i % 100
    print(f"  Заказ {order_id}: закончил (результат: {total})")
    return total

def heavy_compute(n):
    result = 0
    for i in range(5_000_000):
        result += (i * i) % 1234567
    return result

async def fetch_user(user_id):
    print(f"  Пользователь {user_id}: начал запрос")
    await asyncio.sleep(random.uniform(1, 2))
    total = 0
    for i in range(500000):
        if i % 2 == 0:
            total += i
    print(f"  Пользователь {user_id}: закончил (сумма: {total})")
    return total

async def main_async():
    tasks = [fetch_user(i) for i in range(1, 11)]
    results = await asyncio.gather(*tasks)
    return results

def universal_task(task_id):
    print(f"  Задача {task_id}: старт")
    time.sleep(1)
    total = 0
    for i in range(2_000_000):
        total += i * i
    time.sleep(1)
    print(f"  Задача {task_id}: закончила")
    return total

if __name__ == '__main__':
    print("=== ЧАСТЬ 1 - THREADING ===\n")

    print("1. Синхронное выполнение 5 заказов:")
    start = time.time()
    for i in range(1, 6):
        process_order(i)
    sync_time = time.time() - start
    print(f"Время: {sync_time:.2f} секунд\n")

    print("2. Потоковое выполнение 5 заказов:")
    start = time.time()
    threads = []
    for i in range(1, 6):
        t = threading.Thread(target=process_order, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    thread_time = time.time() - start
    print(f"Время: {thread_time:.2f} секунд")
    print(f"Сравнение: потоки быстрее на {sync_time - thread_time:.2f} секунд\n")

    print("=== ЧАСТЬ 2 - MULTIPROCESSING ===\n")

    numbers = [10, 20, 30, 40, 50]

    print("1. Последовательный запуск:")
    start = time.time()
    results_sync = []
    for n in numbers:
        res = heavy_compute(n)
        results_sync.append(res)
        print(f"  n={n}: результат {res}")
    sync_multi_time = time.time() - start
    print(f"Время: {sync_multi_time:.2f} секунд\n")

    print("2. Запуск через multiprocessing Pool:")
    start = time.time()
    with multiprocessing.Pool(processes=4) as pool:
        results_parallel = pool.map(heavy_compute, numbers)
        for n, res in zip(numbers, results_parallel):
            print(f"  n={n}: результат {res}")
    parallel_time = time.time() - start
    print(f"Время: {parallel_time:.2f} секунд")
    print(f"Ускорение: {sync_multi_time / parallel_time:.2f}x\n")

    print("=== ЧАСТЬ 3 - ASYNC ===\n")

    print("Асинхронный запуск 10 задач:")
    start = time.time()
    results_async = asyncio.run(main_async())
    async_time = time.time() - start
    print(f"Время: {async_time:.2f} секунд\n")

    print("=== ЧАСТЬ 4 - СМЕШАННЫЙ СЦЕНАРИЙ ===\n")

    print("1. Последовательный запуск (sync):")
    start = time.time()
    sync_results = []
    for i in range(1, 6):
        sync_results.append(universal_task(i))
    sync_mixed_time = time.time() - start
    print(f"Время: {sync_mixed_time:.2f} секунд\n")

    print("2. Запуск через threading:")
    start = time.time()
    threads_mixed = []
    for i in range(1, 6):
        t = threading.Thread(target=universal_task, args=(i,))
        threads_mixed.append(t)
        t.start()
    for t in threads_mixed:
        t.join()
    thread_mixed_time = time.time() - start
    print(f"Время: {thread_mixed_time:.2f} секунд\n")

    print("3. Запуск через multiprocessing:")
    start = time.time()
    with multiprocessing.Pool(processes=5) as pool:
        multi_results = pool.map(universal_task, range(1, 6))
    multi_mixed_time = time.time() - start
    print(f"Время: {multi_mixed_time:.2f} секунд\n")

    print("=== ИТОГОВОЕ СРАВНЕНИЕ ===")
    print(f"Часть 1 (заказы):")
    print(f"  Синхронно:   {sync_time:.2f} сек")
    print(f"  Threading:   {thread_time:.2f} сек")
    print()
    print(f"Часть 2 (вычисления):")
    print(f"  Последовательно: {sync_multi_time:.2f} сек")
    print(f"  Multiprocessing: {parallel_time:.2f} сек")
    print()
    print(f"Часть 3 (async):")
    print(f"  Асинхронно:  {async_time:.2f} сек")
    print()
    print(f"Часть 4 (смешанный сценарий):")
    print(f"  Sync:        {sync_mixed_time:.2f} сек")
    print(f"  Threading:   {thread_mixed_time:.2f} сек")
    print(f"  Multiprocessing: {multi_mixed_time:.2f} сек")