import multiprocessing
import time

def tugas_hitung():
    print(f"Menjalankan Tugas Hitung pada PID: {multiprocessing.current_process().pid}")
    time.sleep(1)
    print("Tugas Hitung Selesai")

def tugas_kata():
    print(f"Menjalankan Tugas Kata pada PID: {multiprocessing.current_process().pid}")
    time.sleep(1)
    print("Tugas Kata Selesai")

if __name__ == "__main__":
    print("--- Memulai Task Parallelism (NRP Ganjil) ---")
    p1 = multiprocessing.Process(target=tugas_hitung)
    p2 = multiprocessing.Process(target=tugas_kata)
    
    p1.start()
    p2.start()
    
    p1.join()
    p2.join()