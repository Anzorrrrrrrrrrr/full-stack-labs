"""
Лабораторна робота №13. Парсинг сайтів.
Аналіз розкладу занять денної форми ЧНУ (сайт fmi-schedule.chnu.edu.ua).

Джерела даних (за порядком спроби):
  1. API самого сайту розкладу:  /public/semesters, /schedules/full/semester
  2. Офіційне резервне дзеркало розкладу на GitHub (nromanen/schedule-fallback)
  3. Локальна копія JSON у папці data/ (щоб програма працювала офлайн)

Приклади запуску:
  python chnu_schedule.py                       # корпус 8, група 444ск
  python chnu_schedule.py --building 1 --group 305
  python chnu_schedule.py --offline             # лише локальні дані
"""
import argparse
import json
import os
import re
from collections import Counter, defaultdict

import requests

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCES = [
    "http://fmi-schedule.chnu.edu.ua",                                   # сайт
    "https://raw.githubusercontent.com/nromanen/schedule-fallback/main",  # дзеркало
]
WEEKS = ("odd", "even")          # непарний / парний тиждень


# ------------------------- Отримання даних -------------------------
def fetch_json(url):
    resp = requests.get(url, timeout=20, headers={"User-Agent": "chnu-lab-parser/1.0"})
    resp.raise_for_status()
    return resp.json()


def load_semester(semester_id=None, offline=False):
    """Повертає JSON повного розкладу семестру з першого доступного джерела."""
    if not offline:
        for src in SOURCES:
            try:
                is_api = "chnu.edu.ua" in src
                semesters = fetch_json(f"{src}/public/semesters" if is_api
                                       else f"{src}/semesters.json")
                sid = semester_id or pick_semester(semesters)
                url = (f"{src}/schedules/full/semester?semesterId={sid}" if is_api
                       else f"{src}/full-{sid}.json")
                data = fetch_json(url)
                print(f"Дані отримано з {src} (семестр {sid})")
                return data
            except (requests.RequestException, ValueError) as e:
                print(f"Джерело {src} недоступне: {type(e).__name__}")
    data_dir = os.path.join(BASE, "data")
    files = sorted(f for f in os.listdir(data_dir) if f.startswith("full-")) \
        if os.path.isdir(data_dir) else []
    if not files:
        raise SystemExit("Немає доступу до джерел і локальної копії в data/")
    name = f"full-{semester_id}.json" if semester_id else files[-1]
    print(f"Використано локальну копію data/{name}")
    with open(os.path.join(BASE, "data", name), encoding="utf-8") as f:
        return json.load(f)


def pick_semester(semesters):
    """Основний (defaultSemester) семестр, інакше — останній активний."""
    active = [s for s in semesters if not s.get("disable")]
    default = [s for s in active if s.get("defaultSemester")]
    return (default or active)[-1]["id"]


# ------------------------- Розбір розкладу -------------------------
ROOM_RE = re.compile(r"(\d+)\s*(?:-?й)?\s*к(?:орпус|\.)?\s*(\d+\w*)", re.IGNORECASE)


def parse_room(name):
    """'1 к. 39 ауд.' -> ('1', '39'); '3-й корпус 119 ауд.' -> ('3', '119').
    Для онлайн-занять і назв без номера повертає (None, назва)."""
    m = ROOM_RE.search(name or "")
    if m:
        return m.group(1), m.group(2)
    return None, (name or "").strip()


def lessons(data):
    """Генерує заняття як словники: група, день, пара, тиждень, предмет, тип, корпус, аудиторія."""
    for g in data["schedule"]:
        for day in g["days"]:
            for c in day["classes"]:
                for week in WEEKS:
                    les = (c.get("weeks") or {}).get(week)
                    if not les:
                        continue
                    building, room = parse_room((les.get("room") or {}).get("name"))
                    yield {"group": g["group"]["title"], "day": day["day"],
                           "pair": c["class"]["class_name"], "week": week,
                           "subject": les.get("subjectForSite", ""),
                           "type": les.get("lessonType", ""),
                           "building": building, "room": room}


def all_slots(data):
    """Усі можливі слоти тижня: (день, пара, тиждень)."""
    sem = data["semester"]
    return [(d, c["class_name"], w) for d in sem["semester_days"]
            for c in sem["semester_classes"] for w in WEEKS]


# ------------------------- Завдання -------------------------
def busiest_rooms(data, building, top=10):
    """Завдання 1. Аудиторії корпусу з найбільшою кількістю занять.
    Спільна лекція для кількох груп рахується як одне заняття."""
    occupied = {(l["room"], l["day"], l["pair"], l["week"])
                for l in lessons(data) if l["building"] == str(building)}
    return Counter(room for room, *_ in occupied).most_common(top)


def computer_rooms(data, building=None):
    """Аудиторії з комп'ютерною технікою: ті, де проводяться лабораторні
    заняття (на ФМІ лабораторні проходять у комп'ютерних класах)."""
    return sorted({(l["building"], l["room"]) for l in lessons(data)
                   if l["type"] == "LABORATORY" and l["building"]
                   and (building is None or l["building"] == str(building))},
                  key=lambda br: (int(br[0]), int(re.sub(r"\D", "", br[1]) or 0)))


def free_computer_rooms(data, building=None, top=10):
    """Завдання 2. Комп'ютерні аудиторії, що найчастіше залишаються вільними."""
    slots = all_slots(data)
    busy = defaultdict(set)
    for l in lessons(data):
        busy[(l["building"], l["room"])].add((l["day"], l["pair"], l["week"]))
    result = [(f"{b} к. {r} ауд.", len(slots) - len(busy[(b, r)]), len(slots))
              for b, r in computer_rooms(data, building)]
    return sorted(result, key=lambda t: t[1], reverse=True)[:top]


def group_rooms(data, group, top=5):
    """Завдання 3. Аудиторії, де найчастіше проходять заняття групи."""
    cnt = Counter()
    for l in lessons(data):
        if l["group"] == group:
            cnt[f"{l['building']} к. {l['room']} ауд." if l["building"] else l["room"]] += 1
    return cnt.most_common(top)


def main():
    p = argparse.ArgumentParser(description="Аналіз розкладу ЧНУ")
    p.add_argument("--building", default="8", help="номер корпусу (за замовчуванням 8)")
    p.add_argument("--group", default="444ск", help="назва вашої групи")
    p.add_argument("--semester", type=int, help="id семестру")
    p.add_argument("--offline", action="store_true", help="лише локальні дані")
    args = p.parse_args()

    data = load_semester(args.semester, args.offline)
    print(f"Семестр: {data['semester']['description']}, груп: {len(data['schedule'])}\n")
    buildings = Counter(l["building"] for l in lessons(data) if l["building"])

    print(f"1. Найзавантаженіші аудиторії корпусу {args.building}:")
    top = busiest_rooms(data, args.building)
    if not top:
        print(f"   У розкладі немає занять у корпусі {args.building}. "
              f"Корпуси в розкладі: {', '.join(sorted(buildings))}.")
        args.building = buildings.most_common(1)[0][0]
        print(f"   Показуємо найзавантаженіший корпус — {args.building}:")
        top = busiest_rooms(data, args.building)
    for room, n in top:
        print(f"   {args.building} к. {room} ауд. — {n} занять на 2 тижні")

    print("\n2. Комп'ютерні аудиторії, що найчастіше вільні (вільних слотів з усіх):")
    for room, free, total in free_computer_rooms(data):
        print(f"   {room} — {free}/{total} ({free * 100 / total:.0f}% часу вільна)")

    groups = [g["group"]["title"] for g in data["schedule"]]
    print(f"\n3. Аудиторії, де найчастіше займається група {args.group}:")
    if args.group not in groups:
        print(f"   Групу не знайдено. Доступні: {', '.join(groups)}")
    for room, n in group_rooms(data, args.group):
        print(f"   {room} — {n} занять")


if __name__ == "__main__":
    main()
