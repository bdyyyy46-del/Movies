import json
import os

FILE = "movies.json"

DEFAULT = [
    {"title": "The Dark Knight", "year": 2008, "genre": "أكشن", "rating": 9.0},
    {"title": "Inception", "year": 2010, "genre": "خيال علمي", "rating": 8.8},
    {"title": "Interstellar", "year": 2014, "genre": "خيال علمي", "rating": 8.7},
    {"title": "The Godfather", "year": 1972, "genre": "جريمة", "rating": 9.2},
]


def load():
    if os.path.exists(FILE):
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT.copy()


def save(movies):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(movies, f, ensure_ascii=False, indent=2)


def find(movies, name):
    name = name.strip().lower()
    return [m for m in movies if name in m["title"].lower()]


def add(movies, title):
    try:
        year = int(input("السنة: "))
        genre = input("التصنيف: ").strip()
        rating = float(input("التقييم من 10: "))
    except ValueError:
        print("قيمة غير صحيحة، لم يتم الحفظ.")
        return
    movies.append({"title": title, "year": year, "genre": genre, "rating": rating})
    save(movies)
    print("تمت الإضافة ✅")


def main():
    movies = load()
    print("🎬 فاحص الأفلام (اكتب q للخروج)")
    while True:
        name = input("\nاسم الفيلم: ").strip()
        if name.lower() == "q":
            break
        if not name:
            continue
        results = find(movies, name)
        if results:
            for m in results:
                print(f"✅ {m['title']} ({m['year']}) - {m['genre']} - ⭐ {m['rating']}")
        else:
            print("❌ الفيلم غير موجود.")
            if input("تريد إضافته؟ (y/n): ").strip().lower() == "y":
                add(movies, name)


if __name__ == "__main__":
    main()
