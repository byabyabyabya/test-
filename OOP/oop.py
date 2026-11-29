class Monitor:
    razreshenie = "21212*1232"
    nazvanie = "dsfsdhf"
    matrica = 34124
    chast_obnov_ekran = 74873264
class Naushniki:
    nazvanie = " dfdsafsa"
    chuvstvitelnost = 32423412
    mikrofon = True
m1 = Monitor()
m1.chast_obnov_ekran = 123123
m2 = Monitor()
m2.chast_obnov_ekran =7878
m3 = Monitor()
m3.chast_obnov_ekran = 32123
m4 = Monitor()
m4.chast_obnov_ekran = 898989

n1 = Naushniki()
n1.mikrofon = False
n2 = Naushniki()
n2.mikrofon = True
n3 = Naushniki()
n3.mikrofon = False
print(m1.chast_obnov_ekran,m2.chast_obnov_ekran,m3.chast_obnov_ekran,m4.chast_obnov_ekran, "\n", n1.mikrofon, n2.mikrofon, n3.mikrofon )