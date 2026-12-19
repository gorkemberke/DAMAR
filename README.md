# DAMAR · Fatsa

**A mining and logistics strategy game set on Türkiye’s Black Sea coast.**  
**Karadeniz kıyısında geçen bir madencilik ve lojistik strateji oyunu.**

[Play DAMAR / Oyunu oyna](https://damar-fatsa.refreshingcape9.chatgpt.site/?v=33.2) · [English](#english) · [Türkçe](#türkçe) · **v33.2**

![Fatsa on the Black Sea coast / Karadeniz kıyısında Fatsa](dist/fatsa.png)

## English

Your first shipment of bentonite is ready in Fatsa, Ordu. A buyer offers a good price, but freight costs are climbing and a rival has just entered the market. Do you lock in a contract, pay a subcontractor for a reliable delivery, or risk a breakdown with your own truck?

In DAMAR, you run the business from the quarry to the customer. A profitable sale today can change tomorrow’s prices. The game interface is in Turkish.

| Decision | What changes |
| --- | --- |
| Read the morning paper | Weather, labour shortages and export demand affect costs and prices. |
| Plan production | Weigh the cost of premium packaging against what each city will pay. |
| Pick a market | Trade across Türkiye’s 81 provinces and plan international deliveries by truck, rail and ferry. |
| Watch your rivals | Compete for contracts and react when another company undercuts you. |
| Close the day | Review cash flow, your most profitable route and your position among competitors. |

### Run locally

Clone the repository and start a static server with Python 3. No build step is required.

```sh
git clone https://github.com/gorkemberke/DAMAR.git
cd DAMAR
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local game](http://127.0.0.1:8000/). Progress stays in your browser. Use **Kayıt kodu** to back up your game or move it to another browser. The hosted and local versions have separate saves.

**Controls** · Ü opens production · S opens shipping · Enter previews the daily report.

### Economy simulation

With Python 3 and Node.js 18+ on your PATH, run `python3 denge.py --gun 60 --paket 4500`. The script uses the game engine to compare 12 strategies over up to 60 days. It selects the best immediate domestic margin and reports when each strategy reaches ₺500,000 in net cash and ₺1 million in company value. These are separate measures. The simulation does not guarantee a long-term optimum.

## Türkçe

Fatsa’daki ocaktan ilk bentonit sevkiyatın hazır. Alıcı iyi fiyat veriyor ama navlun yükseliyor ve rakibin aynı şehre girdi. Fiyatı sözleşmeyle sabitler misin? Teslimatı taşerona mı bırakırsın, yoksa arıza riskini göze alıp kendi TIR’ını mı gönderirsin?

DAMAR’da ocaktan müşteriye kadar tüm işi sen yönetiyorsun. Bugün kâr ettiğin bir satış, yarın aynı şehirde alacağın fiyatı değiştirebilir. Oyunun dili Türkçedir.

| Karar | Oyuna etkisi |
| --- | --- |
| Sabah gazetesini oku | Hava koşulları, işçi sıkıntısı ve ihracat talebi maliyetlere ve fiyatlara yansır. |
| Üretimi planla | Premium ambalajın ek maliyetini şehirlerin ödeyeceği fiyatla karşılaştır. |
| Pazarını seç | 81 ilde satış yap, yurt dışı sevkiyatlarında TIR, tren ve vapur aktarmalarını planla. |
| Rakiplerini izle | İhalelerde yarış, rakiplerin fiyat kırdığında satış planını değiştir. |
| Günü kapat | Nakit akışını, en kârlı rotanı ve rakipler arasındaki sıranı gör. |

### Bilgisayarında çalıştır

Python 3 kuruluysa aşağıdaki komutları çalıştırıp [oyunu tarayıcıda aç](http://127.0.0.1:8000/). Derleme gerekmez.

```sh
git clone https://github.com/gorkemberke/DAMAR.git
cd DAMAR
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

İlerlemen tarayıcıda saklanır. Canlı site ve yerel oyun ayrı kayıtlar kullanır. **Kayıt kodu** menüsünden yedek alabilir ve başka bir cihazda kaldığın yerden devam edebilirsin.

**Kısayollar** · Ü üretimi açar · S sevkiyatı açar · Enter gün sonu raporunu gösterir.

### Ekonomi simülasyonu

Python 3 ve Node.js 18+ kuruluysa `python3 denge.py --gun 60 --paket 4500` komutuyla 12 stratejiyi en fazla 60 oyun günü boyunca karşılaştırabilirsin. Son parametre, simülasyondaki premium ambalaj maliyetini belirler. Her gün 81 il arasından o an en yüksek marjı sunan seçeneği dener. 500 bin ₺ net nakde ve 1 milyon ₺ şirket değerine ulaşılan günleri ayrı ayrı gösterir. Günlük en yüksek marj, uzun vadede en iyi sonucu garanti etmez.

---

**Technology / Teknoloji** · HTML, CSS, JavaScript, [Three.js](dist/three-LICENSE.txt), [Natural Earth / world-atlas](dist/atlas25.js) · Python + Node.js
