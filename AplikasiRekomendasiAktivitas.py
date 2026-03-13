import random
import datetime

print("=== APLIKASI REKOMENDASI AKTIVITAS HARIAN ===")

sekarang = datetime.datetime.now()
print("Tanggal:", sekarang.strftime("%d-%m-%Y"))
print("Waktu:", sekarang.strftime("%H:%M"))

mood_list = ["Semangat", "Biasa", "Capek"]

aktivitas = {
    "Semangat": ["Olahraga", "Memasak", "Membersihkan kamar"],
    "Biasa": ["Membaca buku", "Menonton film", "Jalan santai"],
    "Capek": ["Istirahat", "Mendengarkan musik", "Tidur"]
}

mood_hari_ini = random.choice(mood_list)

print("\nMood hari ini:", mood_hari_ini)

rekomendasi = random.choice(aktivitas[mood_hari_ini])
print("Rekomendasi aktivitas:", rekomendasi)

if mood_hari_ini == "Semangat":
    print("Ayokk kita produktif hari ini!")
elif mood_hari_ini == "Biasa":
    print("Santai dulu gak siee.")
else:
    print("Istirahat dulu yaa, kasian klo dipaksain.")

print("\nMakasii udah pakai aplikasi inii.")