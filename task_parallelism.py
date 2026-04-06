import multiprocessing
import time

def tugas_pemrosesan_teks():
    print(f"Tugas A (Teks) dimulai pada Process ID: {multiprocessing.current_process().pid}")
    time.sleep(2)
    print("Tugas A Selesai.")

def tugas_perhitungan_matematika():
    print(f"Tugas B (Matematika) dimulai pada Process ID: {multiprocessing.current_process().pid}")
    time.sleep(2)
    result = sum(i for i in range(1000000))
    print(f"Tugas B Selesai. Hasil: {result}")

if __name__ == "__main__":
    print("--- Memulai Task Parallelism ---")
    start_time = time.time()

    p1 = multiprocessing.Process(target=tugas_pemrosesan_teks)
    p2 = multiprocessing.Process(target=tugas_perhitungan_matematika)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end_time = time.time()
    print(f"Total waktu eksekusi: {end_time - start_time:.2f} detik")