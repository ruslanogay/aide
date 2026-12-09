"""Собирает index.html из template.html. Контакты и цены — в config ниже."""
import html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = {
    "youtube": "",          # ссылка на канал; пусто = кнопка «скоро»
    "whatsapp": "77086926576",  # номер в формате 77001234567
    "telegram": "",         # ник без @
    "email": "",
}
c = CONFIG
btns = []
if c["whatsapp"]: btns.append(f'<a class="btn solid" href="https://wa.me/{c["whatsapp"]}" target="_blank" rel="noopener">Написать в WhatsApp</a>')
if c["whatsapp"]: btns.append(f'<a class="btn" href="tel:+{c["whatsapp"]}">Позвонить: +7 708 692 65 76</a>')
if c["telegram"]: btns.append(f'<a class="btn" href="https://t.me/{c["telegram"]}" target="_blank" rel="noopener">Написать в Telegram</a>')
if c["email"]: btns.append(f'<a class="btn" href="mailto:{c["email"]}">{html.escape(c["email"])}</a>')
if not btns: btns.append('<a class="btn" aria-disabled="true">Контакты скоро появятся</a>')
yt = (f'<a class="btn solid" href="{c["youtube"]}" target="_blank" rel="noopener">Смотреть на YouTube</a>' if c["youtube"]
      else '<a class="btn" aria-disabled="true">Канал скоро откроется</a>')
s = (ROOT/"src/template.html").read_text()
for k, v in {"<!--YT-->": yt, "<!--CONTACTS-->": "\n".join(btns)}.items():
    assert k in s, k; s = s.replace(k, v)
(ROOT/"index.html").write_text(s)
print("ok", len(s))
