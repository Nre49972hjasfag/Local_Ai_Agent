from tools import (
    ask,
    choose,
    search_query,
    check_websites,
    search_homepage,
    research_webpages,
    save_report,
)
import time

AESTHETIC = "Y2K Print"
NICHE = "Streetwear & Graphic Design"

# Запись времени выполнения
total_start = time.perf_counter()

# 1. Поиск брендов и дизайн-студий в стиле Y2K
print("\n🔍 Searching Y2K print brands & studios...")
results = search_query(AESTHETIC, NICHE)
results = check_websites(results)

print("🎯 Selecting top Y2K brands...")
start = time.perf_counter()
brands = choose(
    "0_choose_brands.md",
    aesthetic=AESTHETIC,
    niche=NICHE,
    results=results,
)
for brand in brands:
    print("  💿", brand["name"])
print(f"⏳ Brands selected ({time.perf_counter() - start:.1f}s)")

# 2. Исследование визуального стиля и принтов каждого бренда
research = []
for i, brand in enumerate(brands, 1):
    name = brand["name"]
    website = brand["url"]

    print(f"\n🌐 Exploring {name}...")
    homepage, pages = search_homepage(website)

    print("📑 Choosing lookbook & print pages...")
    start = time.perf_counter()
    pages = choose(
        "1_choose_pages.md",
        niche=NICHE,
        name=name,
        website=website,
        homepage=homepage,
        pages=pages,
    )
    elapsed = time.perf_counter() - start
    if not pages:
        pages = [website]
        print(f"⚠️ No pages chosen - using homepage ({elapsed:.1f}s)")
    else:
        print(f"  ✨ {len(pages)} pages selected ({elapsed:.1f}s)")

    print("👁️ Analyzing Y2K graphic prints & aesthetics...")
    notes = research_webpages(
        NICHE,
        name,
        website,
        pages,
    )

    print("🎨 Creating Y2K brand style overview...")
    start = time.perf_counter()
    brand_overview = ask(
        "3_create_brand_overview.md",
        niche=NICHE,
        name=name,
        website=website,
        notes=notes,
    )
    filename = f"y2k_brand_{i}.md"
    save_report(filename, brand_overview)
    print(f"💾 Saved {filename} ({time.perf_counter() - start:.1f}s)")

    research.append({
        "name": name,
        "website": website,
        "overview": brand_overview,
    })
    del notes, brand_overview, homepage, pages

# 3. Создание финального отчёта по трендам Y2K Print
print("\n📊 Creating final Y2K print trend & market report...")
start = time.perf_counter()
report = ask(
    "4_create_final_report.md",
    max_tokens=3000,
    aesthetic=AESTHETIC,
    niche=NICHE,
    research=research,
)
save_report("y2k_print_research.md", report)
print(f"💾 Saved y2k_print_research.md ({time.perf_counter() - start:.1f}s)")

print("\n⚡ Y2K Print research complete!")
print(f"⏳ Total execution time: {time.perf_counter() - total_start:.1f}s")
