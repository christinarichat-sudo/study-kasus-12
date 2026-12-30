class TaskPriorityQueue:
    def __init__(self):
        self.heap = []
        self.urutan_kedatangan = 0

    # Memasukkan pasien ke antrean
    def enqueue(self, prioritas, nama, keluhan):
        pasien = (prioritas, self.urutan_kedatangan,
                  nama, keluhan)

        self.urutan_kedatangan += 1
        self.heap.append(pasien)

        self._sift_up(len(self.heap) - 1)

    # Heapify Up
    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index][:2] < self.heap[parent][:2]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    # Heapify Down
    def _sift_down(self, index):
        n = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            terkecil = index

            if (left < n and
                self.heap[left][:2] < self.heap[terkecil][:2]):
                terkecil = left

            if (right < n and
                self.heap[right][:2] < self.heap[terkecil][:2]):
                terkecil = right

            if terkecil == index:
                break

            self.heap[index], self.heap[terkecil] = (
                self.heap[terkecil], self.heap[index]
            )

            index = terkecil

    # Melihat pasien paling kritis tanpa menghapusnya
    def peek_next_patient(self):
        if not self.heap:
            return None

        return self.heap[0]

    # Mengeluarkan pasien paling kritis
    def extract_min(self):
        if not self.heap:
            return None

        pasien = self.heap[0]
        terakhir = self.heap.pop()

        if self.heap:
            self.heap[0] = terakhir
            self._sift_down(0)

        return pasien

    # Menampilkan isi heap
    def tampilkan_heap(self):
        for pasien in self.heap:
            print(
                f"Level {pasien[0]} - "
                f"{pasien[2]} ({pasien[3]})"
            )

    # Menampilkan seluruh pasien yang dilayani
    def proses_semua_pasien(self):
        print("\n=== URUTAN PELAYANAN PASIEN ===")

        nomor = 1

        while self.heap:
            pasien = self.extract_min()

            print(
                f"{nomor}. {pasien[2]} - "
                f"Level {pasien[0]} - {pasien[3]}"
            )

            nomor += 1


# PROGRAM UTAMA
antrian = TaskPriorityQueue()

# Memasukkan enam pasien
data_pasien = [
    (3, "Andi", "Demam Tinggi"),
    (5, "Budi", "Flu Ringan"),
    (1, "Citra", "Serangan Jantung"),
    (2, "Deni", "Patah Tulang"),
    (4, "Eka", "Luka Ringan"),
    (1, "Fajar", "Sesak Napas Berat")
]

print("=== SISTEM ANTREAN IGD ===")

for data in data_pasien:
    antrian.enqueue(*data)

print("\n=== ISI MIN-HEAP ===")
antrian.tampilkan_heap()

# Fitur peek
print("\n=== PEEK NEXT PATIENT ===")

pasien = antrian.peek_next_patient()

if pasien:
    print("Pasien paling kritis:", pasien[2])
    print("Tingkat prioritas:", pasien[0])
    print("Keluhan:", pasien[3])

# Membuktikan peek tidak menghapus pasien
print("\nJumlah antrean setelah peek:", len(antrian.heap))

# Memproses seluruh pasien
antrian.proses_semua_pasien()