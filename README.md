🏋️‍♂️ Python & OOP: Fitness Takip ve Sağlıklı Yaşam Sistemi
Bu proje, kullanıcıların fiziksel gelişimlerini izlemelerine, antrenman ve beslenme programlarını yönetmelerine olanak tanıyan, Nesne Yönelimli Programlama (OOP) prensipleriyle geliştirilmiş kapsamlı bir fitness yönetim platformudur. Kullanıcı verilerini analiz ederek BMI (Vücut Kitle Endeksi) hesaplaması yapar ve kişiselleştirilmiş hedefler belirlemeye yardımcı olur.

🌟 Öne Çıkan Özellikler
📊 Kişisel Veri Analizi: Boy, kilo, yaş ve cinsiyet bilgilerine göre anlık sağlık metrikleri hesaplama.

🏃 Antrenman Takibi: Farklı egzersiz türlerini (Kardiyo, Kuvvet vb.) süre ve yoğunluk bazlı kaydetme.

🍎 Beslenme ve Kalori Yönetimi: Günlük alınan kalorilerin ve makro besin değerlerinin takibi.

📈 İlerleme Raporları: Grafik ve tablolarla desteklenmiş görsel gelişim takibi.

🎯 Hedef Belirleme: Kilo verme, kas kütlesi artırma veya formu koruma gibi hedeflere yönelik planlama.

🔒 Güvenli Veri Saklama: Kullanıcı profillerinin ve geçmiş verilerin düzenli olarak arşivlenmesi.

🛠️ Teknik Altyapı ve Mimari
Programlama Dili: Python 3.x

Mimari: Nesne Yönelimli Programlama (Sınıf yapıları: User, Workout, Nutrition, Goal)

Arayüz: Modern ve dinamik kullanıcı deneyimi.

Veri Yönetimi: JSON/CSV veya Veritabanı entegrasyonu (kod yapısına göre).

📸 Uygulama Ekran Görüntüleri ve İnceleme
1. Başlangıç ve Karşılama
Sistemin giriş noktasıdır. Kullanıcı dostu bir karşılama ekranı ile motivasyonel bir başlangıç sunar.
<img width="695" height="694" alt="ilk" src="https://github.com/user-attachments/assets/5f05719f-08bb-4a37-8db0-d004ed6b8ac6" />



2. Ana Dashboard (Özet Paneli)
Kullanıcının güncel durumunu, günlük kalori ihtiyacını ve o günkü antrenman özetini tek bir ekranda gösteren merkez paneldir.
<img width="1252" height="689" alt="iki" src="https://github.com/user-attachments/assets/90297816-4594-4d88-ab82-fe398260091b" />


3. Hedef Planlama
Kullanıcının ulaşmak istediği kilo veya performans hedeflerini belirlediği, sürecin zaman çizelgesini takip ettiği kısımdır.
<img width="1012" height="670" alt="beş" src="https://github.com/user-attachments/assets/085f6a8f-3066-413c-a5ab-15cd24f5a618" />


4. Antrenman Günlüğü
Yapılan egzersizlerin detaylıca işlendiği ekrandır. Yakılan tahmini kalori miktarı egzersiz tipine göre burada hesaplanır.
<img width="994" height="626" alt="üç" src="https://github.com/user-attachments/assets/e8ed64d9-7566-4e0f-97af-f6ea89284246" />


5. Beslenme ve Öğün Takibi
Kahvaltı, öğle yemeği ve akşam yemeği gibi öğünlerin kaydedilerek günlük enerji dengesinin izlendiği alandır.
<img width="980" height="633" alt="dört" src="https://github.com/user-attachments/assets/f5cd23aa-9c65-4f60-8bad-c523e4b5da04" />



6. Geçmiş ve Arşiv
Kullanıcının geçmişteki tüm aktivitelerini inceleyebildiği görünümdür.
<img width="971" height="463" alt="dokuz" src="https://github.com/user-attachments/assets/6ac239ba-3131-4be7-94f5-29350e0b3548" />


7. Profil Ayarları Ve Çıkış
Kullanıcının temel fiziksel bilgilerini güncellediği ve uygulama tercihlerini yönettiği bölümdür.
Oturum kapatılmadan önce günlük başarının özetlendiği ve verilerin güvenli bir şekilde kaydedildiği son aşamadır.
<img width="1118" height="697" alt="son" src="https://github.com/user-attachments/assets/b65cf410-55df-4436-85c4-8c4eea0aba98" />


🏗️ Nesne Yönelimli Programlama (OOP) Yapısı
Proje, sürdürülebilir ve geliştirilebilir olması amacıyla aşağıdaki sınıf mimarisi üzerine kurulmuştur:

User Sınıfı: Kullanıcı bilgilerini ve BMI hesaplama metodlarını içerir.

Workout Sınıfı: Egzersiz türleri, süre ve kalori yakımı mantığını yönetir.

Tracker Sınıfı: Tüm verileri bir araya getirerek raporlama işlemlerini yürütür.
