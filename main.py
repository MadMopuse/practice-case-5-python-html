from base64 import b64encode
from html import escape
from pathlib import Path

FONTS = ["Arial", "Georgia", "Verdana", "Times New Roman", "Courier New", "Trebuchet MS"]


def generate(name, description, font, site=""):
    fonts = [font] + [f for f in FONTS if f.lower() != font.lower()][:5]
    buttons = ""
    for i, family in enumerate(fonts):
        label = ("Основной · " if i == 0 else "") + family
        buttons += (
            f'<button aria-pressed="{str(i == 0).lower()}" '
            f'style="font-family: &quot;{escape(family)}&quot;, sans-serif">'
            f'{escape(label)}</button>\n'
        )
    link = ""
    if site.startswith(("https://", "http://")):
        link = f'<a href="{escape(site)}">Официальный сайт ↗</a>'
    # Встраиваем фирменный шрифт для просмотра без интернета.
    data = Path(__file__).with_name("SynergySans.ttf").read_bytes()
    encoded = b64encode(data).decode("ascii")
    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(name)} — Практическая подготовка</title>
<style>
@font-face {{
    font-family: "Synergy Sans";
    src: url(data:font/ttf;base64,{encoded}) format("truetype");
    font-weight: 400;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #f4f4f7; color: #191921; }}
main {{ width: min(940px, 92%); margin: 6vh auto; }}
header, article, footer {{ padding: clamp(22px, 5vw, 52px); }}
header {{ background: #161721; color: white; border-radius: 22px 22px 0 0;
          position: relative; overflow: hidden; }}
header::after {{
    content: "";
    position: absolute;
    width: 330px; height: 330px; right: -155px; top: -135px;
    background: repeating-radial-gradient(circle, transparent 0 12px, #ff204bbb 13px 14px);
    border-radius: 50%;
}}
small {{ color: #ff7481; text-transform: uppercase; letter-spacing: .13em; }}
h1 {{ margin: 38px 0 0; font-size: clamp(28px, 5vw, 54px); overflow-wrap: anywhere;
      position: relative; z-index: 1; }}
article {{ background: white; }}
h2 {{ margin: 0; font-size: 26px; }}
p, a {{ font-size: 18px; line-height: 1.6; white-space: pre-line; }}
a {{ color: #bf002e; }}
footer {{ background: #ffe6ea; border-radius: 0 0 22px 22px; }}
nav {{ display: flex; flex-wrap: wrap; gap: 9px; margin-top: 20px; }}
button {{ font-size: 16px; padding: 11px 16px; border-radius: 24px;
          border: 1px solid #e1b5bc; background: white; color: inherit; cursor: pointer; }}
button:hover {{ border-color: #161721; }}
button[aria-pressed="true"] {{ background: #161721; color: white; }}
</style>
</head>
<body style="font-family: &quot;{escape(font)}&quot;, sans-serif">
<main>
<header>
    <small>Практическая подготовка</small>
    <h1>{escape(name)}</h1>
</header>
<article>
    <h2>Об организации</h2>
    <p>{escape(description)}</p>
    {link}
</article>
<footer>
    <h2>Сравнение шрифтов</h2>
    <nav aria-label="Выбор шрифта">{buttons}</nav>
</footer>
</main>
<script>
const buttons = document.querySelectorAll('button');
for (const button of buttons) {{
    button.onclick = () => {{
        document.body.style.fontFamily = button.style.fontFamily;
        for (const item of buttons) {{
            item.setAttribute('aria-pressed', item === button);
        }}
    }};
}}
</script>
</body>
</html>"""
    output = Path(__file__).with_name("index.html")
    import sys
    if "--stdout" in sys.argv:
        sys.stdout.buffer.write(page.encode("utf-8"))
        return
    try:
        from tempfile import NamedTemporaryFile
        with NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
            tmp.write(page.encode("utf-8"))
        Path(tmp.name).replace(output)
    except OSError:
        # Если запись в папку проекта недоступна, сохраняем отдельную копию.
        from tempfile import mkdtemp
        output = Path(mkdtemp(prefix="synergy-")) / "index.html"
        output.write_text(page, encoding="utf-8")
    print("Страница создана:", output)


if __name__ == "__main__":
    generate(
        "Московский финансово-промышленный университет «Синергия»",
        "В университете «Синергия» можно получить среднее профессиональное и высшее "
        "образование. Среди направлений подготовки — информационные технологии, "
        "экономика, управление и дизайн.\n\n"
        "Студенты знакомятся с будущей профессией уже во время учёбы. "
        "На практике они применяют знания по специальности и получают опыт работы. "
        "Университет также сотрудничает с зарубежными вузами и организует стажировки.",
        "Synergy Sans",
        "https://synergy.ru/",
    )



