# Hacker News Data Analysis and Visualization

Bu layihə Hacker News platformasındakı xəbərləri analiz etmək üçün yaradılmışdır. Proqram saytdakı məlumatları toplayır, istifadəçi davranışlarını araşdırır və nəticələri həm mətn, həm də qrafik şəklində təqdim edir.

## Analiz Müşahidələri

Hacker News-dakı postları analiz edərkən aşağıdakı nəticələrə gəldik:

* Başlıq Faktoru: İstifadəçilər əvvəlcə başlığa baxır. Qısa və aydın başlıqlar adətən daha çox like (points) toplayır.
* Like vs Sherh: 
    - Xəbər tipli postlar: Sadə xəbərlərdə like sayı daha yüksək olur.
    - Müzakirə mövzulari: Fikir mübadiləsinə açıq olan postlarda şərh (comments) sayı like sayını üstələyir.
* Nadir Hallar: Bəzən like sayı az olsa da, şərh sayı çox olan postlara rast gəlinir. Bu, adətən çox spesifik və ya mübahisəli mövzular üçün xarakterikdir.
* Trendler: Ümumi trend mövzular hər iki göstəricidə (həm like, həm şərh) digər postları qabaqlayır.

## Quraşdirma ve Istifade Qaydalari

### 1. Yerli (Local) Işə Salma
Proqramı öz kompüterinizdə izolyasiya olunmuş mühitdə işlətmək üçün aşağıdakı addımları izləyin:

1. Virtual mühit (venv) yaradın:
   python -m venv venv

2. Virtual mühiti aktivləşdirin:
   - Windows üçün: venv\Scripts\activate
   - macOS/Linux üçün: source venv/bin/activate

3. Lazımi kitabxanaları yükləyin:
   pip install -r requirements.txt

4. Proqramı işlədin:
   python task.py

Neticə: Analiz nəticələri terminalda görünəcək və hacker_news_analysis.png adlı qrafik faylı layihə qovluğunda yaranacaq.

---

### 2. Docker vasitesile Işə Salma
Docker istifadə etdikdə bütün quraşdırmalar avtomatik olaraq konteyner daxilində baş verir:

1. Imici (Image) yarat:
   docker build -t hn-app .

2. Konteyneri işə sal:
   docker run hn-app

Docker-de Qrafikle Bagli Vacib Qeyd:
Docker ilə işlətdiyiniz zaman proqram uğurla çalışacaq və terminalda bütün analizləri göstərəcək. Lakin, siz qovluqda yaranan PNG qrafikini görə bilməyəcəksiniz. Bunun səbəbi:
* Docker tamamilə qapalı bir mühitdə işləyir.
* Proqram şəkli yaradır və Docker-in daxili yaddaşına yazır.
* Docker-in sizin kompüterinizdəki qovluqlara birbaşa çıxışı olmadığı üçün həmin şəkil konteyner daxilində qalır və proses bitdikdə silinir.

## Fayllarin Saxlanilmasi
Proqram hər dəfə işləyəndə köhnə hacker_news_analysis.png faylını ən yeni nəticə ilə yeniləyir. Beləliklə, qovluğunuzda artıq fayllar yaranmır və həmişə ən son analizi görmüş olursunuz.