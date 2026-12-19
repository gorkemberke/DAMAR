<div align="center">

# DAMAR · Fatsa

**Mining, trade & logistics simulation**  
**Madencilik, ticaret ve lojistik simülasyonu**

[**Play DAMAR · Oyunu oyna**](https://damar-fatsa.refreshingcape9.chatgpt.site/?v=33.2)   •   [English](#english)   •   [Türkçe](#türkçe)   •   [Developer guide · Geliştirici rehberi](#development)

</div>

![Fatsa on Türkiye’s Black Sea coast • Karadeniz kıyısında Fatsa](dist/fatsa.png)

## English

**DAMAR** is a browser-based business simulation set in Fatsa, a coastal town in Ordu, Türkiye. Players manage a bentonite mining company, taking responsibility for production, packaging, sales and delivery. The challenge is to expand into new markets while keeping enough cash on hand to fund the next production cycle.

A buyer’s offer is only part of the calculation. Freight, packaging and competition determine how much a shipment actually earns. Repeated sales to the same city can depress local prices, so yesterday’s most profitable route may be a poor choice today.

### How the market works

The morning newspaper reports events that change the game’s economy. Two examples from **v33.2** illustrate how the same production plan can lead to different decisions.

| In-game headline | Market effect | Decision |
| --- | --- | --- |
| Zigana Pass closes | Domestic freight rises by 30% for destinations at or east of 39°E. | Compare the margin on an eastern delivery with a lower offer closer to home. |
| A large order arrives from Germany | Export prices at Ünye and delivery offers for Germany rise by 20%. | Compare selling at the port with arranging international delivery. |

### Running the company

- **Production** — Allocate shifts, expand plant capacity and decide which markets justify premium packaging.
- **Sales** — Compare fixed-price contracts with spot offers across Türkiye’s 81 provinces. Rival companies compete for tenders and can undercut local prices.
- **Logistics** — Choose between your own fleet and subcontractors. Follow international shipments on the map across road, rail and ferry connections.
- **Finance** — Review daily cash flow, the most profitable route and your competitive ranking. Track net cash and company value separately as the business grows.

**Interface language** · Turkish. The [live game](https://damar-fatsa.refreshingcape9.chatgpt.site/?v=33.2) runs in a browser without installation.

## Türkçe

**DAMAR**, Ordu’nun Fatsa ilçesinde geçen, tarayıcı tabanlı bir işletme simülasyonudur. Oyuncu bir bentonit işletmesinin üretim, ambalajlama, satış ve sevkiyat kararlarını yönetir. Amaç, yeni pazarlara açılırken bir sonraki üretim döngüsünü finanse edecek nakdi korumaktır.

Bir sevkiyatın kazancını alıcının teklifi kadar navlun, ambalaj maliyeti ve rekabet de belirler. Aynı şehre art arda yapılan satışlar yerel fiyatları düşürebilir. Bu nedenle dün en yüksek kârı sağlayan rota bugün cazibesini kaybedebilir.

### Piyasa nasıl işliyor?

Sabah gazetesindeki haberler oyun içindeki fiyatları ve maliyetleri değiştirir. **V33.2** sürümünden iki örnek, üretim planı aynı kalsa bile satış kararının nasıl değişebileceğini gösteriyor.

| Oyun içi manşet | Piyasaya etkisi | İşletmenin kararı |
| --- | --- | --- |
| Zigana Geçidi kapandı | 39° doğu boylamı ve doğusundaki yurt içi varış noktalarında navlun %30 artar. | Doğu rotasının kârını daha düşük fiyat veren yakın bir alıcının teklifiyle karşılaştırmak. |
| Almanya’dan büyük sipariş | Ünye Limanı’ndaki ihracat fiyatı ve Almanya teslim teklifleri %20 artar. | Limanda satış ile ürünü Almanya’ya kadar taşımanın getirisini karşılaştırmak. |

### İşletme yönetimi

- **Üretim** — Vardiyaları planlayın, tesis kapasitesini artırın ve hangi pazarlarda premium ambalajın maliyetini karşıladığını değerlendirin.
- **Satış** — Türkiye’nin 81 ilindeki serbest piyasa tekliflerini sabit fiyatlı sözleşmelerle karşılaştırın. Rakip şirketlerin ihalelerdeki tekliflerini ve yerel fiyat indirimlerini takip edin.
- **Lojistik** — Kendi filonuzla taşıma ve taşeron hizmeti arasında seçim yapın. Uluslararası sevkiyatları kara yolu, demir yolu ve vapur aktarmalarıyla birlikte haritada izleyin.
- **Finans** — Gün sonu raporunda nakit akışını, en kârlı rotayı ve rakipler arasındaki sıranızı inceleyin. İşletmeniz büyürken net nakdi ve şirket değerini ayrı ayrı takip edin.

**Arayüz dili** · Türkçe. [Oyunu](https://damar-fatsa.refreshingcape9.chatgpt.site/?v=33.2) kurulum yapmadan tarayıcıda açabilirsiniz.

## Quick reference · Hızlı başvuru

| Key / Tuş | English | Türkçe |
| :---: | --- | --- |
| <kbd>Ü</kbd> | Open production | Üretimi aç |
| <kbd>S</kbd> | Open shipping | Sevkiyatı aç |
| <kbd>Enter</kbd> | Preview the daily report | Gün sonu raporunu görüntüle |

**Saved games** · Progress is stored in your browser. The live and local versions use separate saves. Copy your code from **Kayıt kodu** before clearing browser data or switching devices.

**Oyun kayıtları** · İlerlemeniz tarayıcıda saklanır. Canlı site ve yerel sürüm ayrı kayıtlar kullanır. Tarayıcı verilerini temizlemeden veya cihaz değiştirmeden önce **Kayıt kodu** menüsünden kodunuzu kopyalayın.

<a id="development"></a>

## Developer guide · Geliştirici rehberi

### Local setup · Yerel kurulum

Git and Python 3 are sufficient to serve the game locally. No build step is required.  
Oyunu yerel olarak çalıştırmak için Git ve Python 3 yeterlidir. Derleme gerekmez.

```sh
git clone https://github.com/gorkemberke/DAMAR.git
cd DAMAR
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

[Open local game · Yerel oyunu aç](http://127.0.0.1:8000/)

### Economy testing · Ekonomi testi

[**denge.py**](denge.py) · Python 3 + Node.js 18+

```sh
python3 denge.py --gun 60 --paket 4500
```

The script runs the game’s JavaScript engine under Node.js. It compares **12 strategies** by varying the plant level cap, premium packaging and investment decisions. This example runs for up to 60 game days with a premium packaging cost of ₺4,500. It reports when net cash reaches ₺500,000 and company value reaches ₺1 million. Each shipment targets the best immediate domestic margin, so the results are a benchmark for balance changes, not a forecast of optimal play.

Betik, oyunun JavaScript motorunu Node.js üzerinde çalıştırır. Tesisin ulaşabileceği en yüksek seviyeyi, premium ambalaj kullanımını ve yatırım kararlarını değiştirerek **12 stratejiyi** karşılaştırır. Örnek komut, 4.500 ₺ premium ambalaj maliyetiyle en fazla 60 oyun gününü simüle eder. Net nakdin 500 bin ₺’ye ve şirket değerinin 1 milyon ₺’ye ulaştığı günleri ayrı ayrı raporlar. Her sevkiyatta o an en yüksek marjı sunan yurt içi pazar seçilir. Bu yöntem, denge değişikliklerini karşılaştırmaya yarar ve uzun vadede en iyi sonucu garanti etmez.

### Source & credits · Kaynaklar

| File / Dosya | Purpose / İşlev |
| --- | --- |
| [dist/index.html](dist/index.html) | Game logic, interface and styles · Oyun mantığı, arayüz ve stiller |
| [dist/three.min.js](dist/three.min.js) | 3D rendering · 3B görselleştirme · [Three.js license / lisansı](dist/three-LICENSE.txt) |
| [dist/atlas25.js](dist/atlas25.js) | World map data · Dünya haritası verileri · Natural Earth / world-atlas |
| [denge.py](denge.py) | Economy simulation · Ekonomi simülasyonu |
