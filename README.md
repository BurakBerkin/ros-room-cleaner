# ROS Tabanlı Otonom Temizlik Robotu

Bu proje, ROS Noetic kullanılarak TurtleBot3 üzerinde geliştirilen otonom mobil robot simülasyonu çalışmasıdır.

## Proje Amacı

Gazebo ortamında oluşturulan ev simülasyonunda robotun:

- Harita oluşturması
- Harita üzerinde konumlanması
- Odalar arasında otonom hareket etmesi
- Temizlik senaryolarını uygulaması

amaçlanmıştır.

## Gerçekleştirilen Çalışmalar

### SLAM (Haritalama)

- TurtleBot3 kullanılarak ev ortamının haritası çıkarıldı.
- Oluşturulan haritalar kaydedildi ve tekrar kullanıldı.

### Navigasyon

- ROS Navigation Stack kullanıldı.
- Robotun belirlenen hedef noktalara otonom gitmesi sağlandı.
- RViz üzerinden hedef belirleme ve konumlandırma gerçekleştirildi.

### Oda Bazlı Temizlik

- Python kullanılarak oda koordinatları tanımlandı.
- Robotun belirlenen odalara sırasıyla gitmesi sağlandı.
- Oda bazlı temizlik senaryoları geliştirildi.

### Coverage Cleaning Denemeleri

- Zigzag temizlik algoritması geliştirildi.
- Duvar takip (Wall Following) yaklaşımı denendi.
- Alan kaplama (Coverage Cleaning) yöntemleri üzerine çalışmalar yapıldı.

### Simülasyon Ortamı

- Gazebo kullanılarak ev ortamı oluşturuldu.
- TurtleBot3 House ve özel haritalar üzerinde testler gerçekleştirildi.

## Kullanılan Teknolojiler

- ROS Noetic
- TurtleBot3
- Gazebo
- RViz
- Python
- Ubuntu 20.04
- SLAM
- Navigation Stack

## Proje Durumu

Bu proje eğitim ve araştırma amaçlı geliştirilmiş bir robotik simülasyon çalışmasıdır.

Farklı navigasyon ve temizlik algoritmaları test edilerek ROS ekosistemi üzerinde deneyim kazanılmıştır.
