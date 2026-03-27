 # Import library
import numpy as np #library untuk membuat rentang angka
import skfuzzy as fuzz #library untuk membuat fungsi keanggotaan fuzzy
from skfuzzy import control as ctrl #digunakan untuk membuat sistem kontrol fuzzy seperti variabel input, output, dan aturan.
# Membuat variabel input dan output
suhu = ctrl.Antecedent(np.arange(0,40), 'suhu') # suhu sebagai variable input(Antecedent)
kelembapan = ctrl.Antecedent(np.arange(0,100), 'kelembapan') #kelembapan sebagai variable input(Antecedent)
kecepatan_kipas=ctrl.Consequent(np.arange(0,100),'kecepatan_kipas') #kecepatan_kipas sebagai variable output(Consequent)
#himpunan fuzzy suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 10, 20])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 35, 45])
#himpunan fuzzy kelembapan
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 25, 50])
kelembapan['normal'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembab'] = fuzz.trimf(kelembapan.universe, [60, 80, 100])
#himpunan fuzzy kecepatan kipas
kecepatan_kipas['lambat'] = fuzz.trimf(kecepatan_kipas.universe, [0, 25, 50])
kecepatan_kipas['sedang'] = fuzz.trimf(kecepatan_kipas.universe, [25, 50, 75])
kecepatan_kipas['cepat'] = fuzz.trimf(kecepatan_kipas.universe, [50, 75, 100])
# Aturan fuzzy (digunakan untuk menentukan hubungan antara variabel input dan output.)
aturan1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan_kipas['lambat']) # Jika suhu dingin DAN kelembapan kering → kipas lambat
aturan2 = ctrl.Rule(suhu['normal'] | kelembapan['normal'], kecepatan_kipas['sedang']) # Jika suhu normal ATAU kelembapan normal → kipas sedang
aturan3 = ctrl.Rule(suhu['panas'] | kelembapan['lembab'], kecepatan_kipas['cepat']) # Jika suhu panas ATAU kelembapan lembab → kipas cepat
# Membuat sistem kontrol fuzzy
engine = ctrl.ControlSystem ([aturan1, aturan2, aturan3]) # Menggabungkan semua aturan ke dalam satu sistem kontrol fuzzy
system = ctrl.ControlSystemSimulation(engine) # Membuat simulasi sistem fuzzy   
# Input nilai suhu dan kelembapan
system.input['suhu'] = 30
system.input['kelembapan'] = 70                 
# Menghitung output kecepatan kipas
system.compute()
print("Kecepatan_kipas:", system.output['kecepatan_kipas'])
#visualisasi grafik fungsi keanggotaan untuk variabel suhu, kelembapan, dan kecepatan kipas
suhu.view()#menampilkan grafik fungsi keanggotaan untuk variabel suhu
kelembapan.view()#menampilkan grafik fungsi keanggotaan untuk variabel kelembapan
kecepatan_kipas.view()#menampilkan grafik fungsi keanggotaan untuk variabel kecepatan kipas
input("Tekan ENTER untuk keluar") # agar program tidak langsung keluar setelah menampilkan grafik, sehingga pengguna dapat melihat hasilnya terlebih dahulu.



