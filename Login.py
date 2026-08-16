from PyQt5.QtWidgets import *
import json

class login(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("font-size: 20px")
        self.setFixedSize(500, 300)

        self.v_main_lay = QVBoxLayout()

        self.name = QLineEdit()
        self.name.setPlaceholderText("Ismingizni kiriting ")
        self.v_main_lay.addWidget(self.name)

        self.last = QLineEdit()
        self.last.setPlaceholderText("Familyangizni kiriting ")
        self.v_main_lay.addWidget(self.last)

        self.age = QLineEdit()
        self.age.setPlaceholderText("Yoshingizni kiriting ")
        self.v_main_lay.addWidget(self.age)

        self.sex_lay = QHBoxLayout()
        self.jins = QLabel("Jinsingiz: ")
        self.r_male = QRadioButton("Male")
        self.r_male.setChecked(True)
        self.r_female = QRadioButton("Female")
        self.sex_lay.addWidget(self.jins)
        self.sex_lay.addWidget(self.r_male)
        self.sex_lay.addWidget(self.r_female)
        self.v_main_lay.addLayout(self.sex_lay)

        self.cmb_region = QComboBox()
        self.cmb_region.addItem("Viloyatni tanlang")
        self.cmb_region.model().item(0).setEnabled(False)
        self.cmb_region.addItems([
    "Andijon",
    "Buxoro",
    "Fargona",
    "Jizzax",
    "Namangan",
    "Navoiy",
    "Qashqadaryo",
    "Qoraqalpogiston Respublikasi",
    "Samarqand",
    "Sirdaryo",
    "Surxondaryo",
    "Toshkent",
    "Xorazm"
])
        self.cmb_region.setCurrentIndex(0)
        self.v_main_lay.addWidget(self.cmb_region)

        self.cmb_town = QComboBox()
        self.cmb_town.addItem("Shahar yoki tumanni tanlang")
        self.cmb_town.model().item(0).setEnabled(False)
        self.cmb_town.setCurrentIndex(0)
        self.v_main_lay.addWidget(self.cmb_town)
        self.cmb_region.currentIndexChanged.connect(self.update_towns)

        self.btn_lay = QHBoxLayout()

        self.submit_btn = QPushButton("SUBMIT")
        self.submit_btn.clicked.connect(self.Submit)
        self.btn_lay.addWidget(self.submit_btn)

        self.exit_btn = QPushButton("EXIT")
        self.exit_btn.clicked.connect(exit)
        self.btn_lay.addWidget(self.exit_btn)

        self.v_main_lay.addLayout(self.btn_lay)

        self.setLayout(self.v_main_lay)

    def update_towns(self):
        region = self.cmb_region.currentText()
        towns = {
    "Andijon": [
        "Andijon tumani",
        "Asaka tumani",
        "Baliqchi tumani",
        "Bostan tumani",
        "Buloqboshi tumani",
        "Izboskan tumani",
        "Jalaquduq tumani",
        "Marhamat tumani",
        "Oltinkol tumani",
        "Paxtaobod tumani",
        "Qorgontepa tumani",
        "Shahrixon tumani",
        "Ulugnor tumani",
        "Xojaobod tumani"
    ],

    "Buxoro": [
        "Buxoro tumani",
        "Gijduvon tumani",
        "Jondor tumani",
        "Kogon tumani",
        "Olot tumani",
        "Peshku tumani",
        "Qorakol tumani",
        "Qorovulbozor tumani",
        "Romitan tumani",
        "Shofirkon tumani",
        "Vobkent tumani"
    ],

    "Fargona": [
        "Bagdod tumani",
        "Beshariq tumani",
        "Buvayda tumani",
        "Dangara tumani",
        "Fargona tumani",
        "Furqat tumani",
        "Oltiariq tumani",
        "Qoshtepa tumani",
        "Quva tumani",
        "Rishton tumani",
        "Sox tumani",
        "Toshloq tumani",
        "Uchkoprik tumani",
        "Yozyovon tumani"
    ],

    "Jizzax": [
        "Arnasoy tumani",
        "Baxmal tumani",
        "Dostlik tumani",
        "Forish tumani",
        "Gallaorol tumani",
        "Jizzax tumani",
        "Mirzachol tumani",
        "Paxtakor tumani",
        "Sharof Rashidov tumani",
        "Yangiobod tumani",
        "Zarbdor tumani",
        "Zomin tumani"
    ],

    "Namangan": [
        "Chortoq tumani",
        "Chust tumani",
        "Kosonsoy tumani",
        "Mingbuloq tumani",
        "Namangan tumani",
        "Norin tumani",
        "Pop tumani",
        "Toraqorgon tumani",
        "Uchqorgon tumani",
        "Uychi tumani",
        "Yangiqorgon tumani"
    ],

    "Navoiy": [
        "Karmana tumani",
        "Konimex tumani",
        "Navbahor tumani",
        "Nurota tumani",
        "Qiziltepa tumani",
        "Tomdi tumani",
        "Uchquduq tumani",
        "Xatirchi tumani"
    ],

    "Qashqadaryo": [
        "Chiroqchi tumani",
        "Dehqonobod tumani",
        "Guzor tumani",
        "Kasbi tumani",
        "Kitob tumani",
        "Koson tumani",
        "Mirishkor tumani",
        "Muborak tumani",
        "Nishon tumani",
        "Qamashi tumani",
        "Qarshi tumani",
        "Shahrisabz tumani",
        "Yakkabog tumani"
    ],

    "Samarqand": [
        "Bulungur tumani",
        "Ishtixon tumani",
        "Jomboy tumani",
        "Kattaqorgon tumani",
        "Narpay tumani",
        "Nurobod tumani",
        "Oqdaryo tumani",
        "Paxtachi tumani",
        "Pastdargom tumani",
        "Payariq tumani",
        "Qoshrabot tumani",
        "Samarqand tumani",
        "Toyloq tumani",
        "Urgut tumani"
    ],

    "Sirdaryo": [
        "Boyovut tumani",
        "Guliston tumani",
        "Mirzaobod tumani",
        "Oqoltin tumani",
        "Sayxunobod tumani",
        "Sardoba tumani",
        "Sirdaryo tumani",
        "Xovos tumani"
    ],

    "Surxondaryo": [
        "Angor tumani",
        "Bandixon tumani",
        "Boysun tumani",
        "Denov tumani",
        "Jorqorgon tumani",
        "Muzrabot tumani",
        "Oltinsoy tumani",
        "Qiziriq tumani",
        "Qumqorgon tumani",
        "Sariosiyo tumani",
        "Sherobod tumani",
        "Shorchi tumani",
        "Termiz tumani",
        "Uzun tumani"
    ],

    "Toshkent": [
        "Toshkent shahri",
        "Bekobod tumani",
        "Boka tumani",
        "Bostanliq tumani",
        "Chinoz tumani",
        "Ohangaron tumani",
        "Oqqorgon tumani",
        "Parkent tumani",
        "Piskent tumani",
        "Quyi Chirchiq tumani",
        "Orta Chirchiq tumani",
        "Yangiyol tumani",
        "Yuqori Chirchiq tumani",
        "Zangiota tumani"
    ],

    "Xorazm": [
        "Bogot tumani",
        "Gurlan tumani",
        "Hazorasp tumani",
        "Xiva tumani",
        "Xonqa tumani",
        "Qoshkopir tumani",
        "Shovot tumani",
        "Tuproqqala tumani",
        "Urganch tumani",
        "Yangiariq tumani",
        "Yangibozor tumani"
    ],

    "Qoraqalpogiston Respublikasi": [
        "Amudaryo tumani",
        "Beruniy tumani",
        "Buzatov tumani",
        "Chimboy tumani",
        "Ellikqala tumani",
        "Kegeyli tumani",
        "Moynoq tumani",
        "Nukus tumani",
        "Qanlikol tumani",
        "Qongirot tumani",
        "Qoraozak tumani",
        "Shumanay tumani",
        "Taxtakopir tumani",
        "Tortkol tumani",
        "Xojayli tumani"
    ]
}
        self.cmb_town.clear()
        self.cmb_town.addItem("Tumanni tanlang")
        self.cmb_town.model().item(0).setEnabled(False)


        if region in towns:
            self.cmb_town.addItems(towns[region])
        
    def Submit(self):
        if (
            self.name.text().strip()
            and self.last.text().strip()
            and self.age.text().strip()
            and self.cmb_region.currentText() != "Viloyatni tanlang"
            and self.cmb_town.currentText() != "Shahar yoki tumanni tanlang"):

            f = open("json.json", "r")
            users = json.load(f)
            f.close()

            users.append({
                "name": self.name.text().capitalize(),
                "last": self.last.text().capitalize(),
                "age": self.age.text(),
                "sex": "Male" if self.r_male.isChecked() else "Female",
                "region": self.cmb_region.currentText(),
                "town": self.cmb_town.currentText()})

            f = open("json.json", "w")
            json.dump(users, f)
            f.close()

            self.rahmat = QMessageBox()
            self.rahmat.setWindowTitle("Rahmat")
            self.rahmat.setText("Ma'lumotlaringiz qabul qilindi")
            self.rahmat.setIcon(QMessageBox.Information)
            self.rahmat.setStandardButtons(QMessageBox.Ok)
            self.rahmat.buttonClicked.connect(self.clear_fields)
            self.rahmat.exec_()
        else:
            QMessageBox.warning(self, "Xatolik", "Maydonni toldiring!")

    def clear_fields(self):
        self.name.clear()
        self.last.clear()
        self.age.clear()
        self.r_male.setChecked(True)
        self.cmb_region.setCurrentIndex(0)

app = QApplication([])
site = login()


site.show()
app.exec_()