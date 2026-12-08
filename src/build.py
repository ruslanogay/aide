"""Собирает index.html из template.html. Контакты и цены — в config ниже."""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "price": "≈ 1 000 000 ₸ в год",
    "youtube": "",          # ссылка на канал; пусто = кнопка «скоро»
    "whatsapp": "",         # номер в формате 77001234567
    "telegram": "",         # ник без @
    "email": "",
    "co_name": "Второй сооснователь",
    "co_role": "Сооснователь",
    "co_text": "Наставник Руслана, вместе с ним ведёт AIDE.",
}
PHYS = ["Физика — наука о природе","Научные методы изучения природы","Физические величины","Точность измерений","Векторы и скаляры","Механическое движение","Относительность движения","Равномерное и неравномерное движение","Графики движения","Молекулярное строение вещества","Движение молекул. Диффузия. Взаимодействие тел","Инерция. Масса тела","Плотность вещества","Инерция в жизни","Сила","Сила тяжести","Вес тела","Деформация. Сила упругости","Закон Гука","Сила трения","Сложение сил","Давление","Давление в жидкостях и газах. Закон Паскаля","Гидростатическое давление","Сообщающиеся сосуды","Гидравлические машины","Атмосферное давление","Измерение атмосферного давления. Барометры","Манометры. Насосы","Сила Архимеда","Плавание тел","Механическая работа. Мощность","Энергия. Кинетическая и потенциальная энергия","Превращения энергии","Закон сохранения энергии","Простые механизмы","Движение тела и его центра масс","Условие равновесия рычага","КПД простых механизмов","Наука о небесных телах","Солнечная система","Основы календаря"]
BIO = ["Экосистемы Казахстана (3D)","Антропогенный фактор","Экологические сукцессии","Особо охраняемые территории Казахстана","Красная книга Республики Казахстан","Царства живых организмов","Внешнее строение беспозвоночных и позвоночных","Дихотомический метод","Клетка. Растительная и животная клетка"]
PRIVATE = {"p33"}  # ссылка пока открыта только владельцу
links = dict(l.split() for l in open(ROOT/"src/links.txt"))
def ol(prefix, names):
    out = ['<ol>']
    for i, n in enumerate(names, 1):
        k = f"{prefix}{i}"
        if k in PRIVATE: out.append(f'<li>{html.escape(n)} <span class="muted">(скоро)</span></li>')
        else: out.append(f'<li><a href="https://claude.ai/artifact/{links[k]}" target="_blank" rel="noopener">{html.escape(n)}</a></li>')
    return "\n".join(out + ['</ol>'])
c = CONFIG
btns = []
if c["whatsapp"]: btns.append(f'<a class="btn solid" href="https://wa.me/{c["whatsapp"]}" target="_blank" rel="noopener">Написать в WhatsApp</a>')
if c["telegram"]: btns.append(f'<a class="btn" href="https://t.me/{c["telegram"]}" target="_blank" rel="noopener">Написать в Telegram</a>')
if c["email"]: btns.append(f'<a class="btn" href="mailto:{c["email"]}">{html.escape(c["email"])}</a>')
if not btns: btns.append('<a class="btn" aria-disabled="true">Контакты скоро появятся</a>')
yt = (f'<a class="btn solid" href="{c["youtube"]}" target="_blank" rel="noopener">Смотреть на YouTube</a>' if c["youtube"]
      else '<a class="btn" aria-disabled="true">Канал скоро откроется</a>')
s = (ROOT/"src/template.html").read_text()
for k, v in {"<!--PHYS-->": ol("p", PHYS), "<!--BIO-->": ol("b", BIO), "<!--PRICE-->": c["price"],
             "<!--YT-->": yt, "<!--CONTACTS-->": "\n".join(btns), "<!--CONAME-->": c["co_name"],
             "<!--COROLE-->": c["co_role"], "<!--COTEXT-->": c["co_text"]}.items():
    assert k in s, k; s = s.replace(k, v)
(ROOT/"index.html").write_text(s)
print("ok", len(s))
