# Фотографії сайту

Усі фото взято з офіційного сайту villa-livorno.com. Кожне зберігається у двох розмірах:

- `name.jpg` — 1600 px по довшій стороні (перегляд на весь екран, великі екрани);
- `name-sm.jpg` — 800 px (картки, мобільні пристрої; браузер обирає сам через `srcset`).

Як замінити або додати фото:

1. Збережіть два файли з тією самою назвою (`name.jpg` і `name-sm.jpg`), JPG, якість ~80.
2. Запустіть `python3 _build/build.py`. Якщо файлу немає, слот показує фірмову ілюстрацію замість фото.

| Назви | Де показуються |
|---|---|
| `hero`, `hero-summer`, `villa-evening`, `villa-summer`, `villa-night`, `villa-winter`, `reception` | Перші екрани, «Про віллу», CTA-блоки, галерея |
| `room-<id>-1…N` | Фото номерів: `standard`, `standard-plus`, `standard-improved`, `attic-junior`, `family`, `triple`, `family-improved`, `attic-suite`, `suite`, `suite-improved` (кількість — поле `n` у `ROOMS`, `_build/content.py`) |
| `pool-*` | Басейн (зима, літо, вечір, ніч), сторінка «Послуги» |
| `banya`, `banya-*` | Баня на дровах |
| `chan`, `chan-*` | Чани-джакузі |
| `restaurant`, `restaurant-*` | Ресторан |
| `wedding`, `romance-gazebo` | Весілля, пропозиції та свята |
| `kids-room`, `lounge-room`, `parking`, `parking-2` | Дитяча кімната, зона відпочинку, паркінг |
