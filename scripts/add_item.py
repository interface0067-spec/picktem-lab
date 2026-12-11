#!/usr/bin/env python3
"""픽템연구소 상품 링크 페이지에 상품 1개를 추가한다.

사용 예:
  python3 scripts/add_item.py \
    --name "홈플래닛 PTC 타워 리모컨 온풍기, DQ2133R, 화이트" \
    --short "PTC 타워 리모컨 온풍기" \
    --price 39990 --list-price 111000 --discount 63 \
    --image /workspace/browser/shorts_item_2-2026-12-12-074003.png \
    --link https://link.coupang.com/a/jpi4s85N0u \
    --keywords "홈플래닛 온풍기 PTC 타워" --tags "계절가전,온풍기" \
    --date 2026-12-13

동작:
  1) items.json에서 가장 큰 번호 + 1 을 새 번호(#004, #005 …)로 부여
  2) 이미지를 assets/item{번호}.png 로 정사각형(최대 600px) PNG 변환 후 저장
  3) items.json 에 항목을 추가하고 "updated" 날짜를 갱신
  (페이지는 번호 내림차순으로 그리므로 새 상품이 자동으로 맨 위에 온다)
"""
import argparse, json, os, shutil, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ITEMS = ROOT / "items.json"
ASSETS = ROOT / "assets"


def load():
    with open(ITEMS, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        data = {"items": data}
    data.setdefault("items", [])
    return data


def save(data):
    data["items"].sort(key=lambda it: int(it["id"]))
    with open(ITEMS, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def make_image(src: Path, dst: Path):
    try:
        from PIL import Image
    except ImportError:
        shutil.copyfile(src, dst)
        return
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    im.thumbnail((600, 600), Image.LANCZOS)
    im.save(dst, optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="쿠팡 상품 전체 이름")
    ap.add_argument("--short", default="", help="카드에 크게 보일 짧은 이름 (없으면 name 사용)")
    ap.add_argument("--price", type=int, required=True, help="판매가(원)")
    ap.add_argument("--list-price", type=int, default=0, help="정가(원), 없으면 0")
    ap.add_argument("--discount", type=int, default=0, help="할인율(%%), 없으면 0")
    ap.add_argument("--image", required=True, help="상품 이미지 파일 경로")
    ap.add_argument("--link", required=True, help="쿠팡 파트너스 단축 링크")
    ap.add_argument("--keywords", default="", help="검색용 키워드(공백 구분)")
    ap.add_argument("--tags", default="", help="카드 상단 태그(쉼표 구분)")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--id", type=int, default=None, help="번호 직접 지정(기본: 자동 증가)")
    a = ap.parse_args()

    data = load()
    items = data["items"]
    if any(it["link"] == a.link for it in items):
        print("이미 등록된 링크입니다:", a.link)
        return 1

    new_id = a.id if a.id else (max([int(it["id"]) for it in items], default=0) + 1)
    if any(int(it["id"]) == new_id for it in items):
        print(f"번호 #{new_id:03d} 가 이미 있습니다. 다른 번호를 쓰세요.")
        return 1

    src = Path(a.image).expanduser()
    if not src.is_absolute():
        src = (Path.cwd() / src).resolve()
    if not src.exists():
        print("이미지 파일이 없습니다:", src)
        return 1

    ASSETS.mkdir(parents=True, exist_ok=True)
    dst = ASSETS / f"item{new_id}.png"
    make_image(src, dst)

    item = {
        "id": new_id,
        "date": a.date,
        "name": a.name.strip(),
        "short": (a.short or a.name).strip(),
        "keywords": a.keywords.strip(),
        "price": a.price,
        "listPrice": a.list_price or 0,
        "discount": a.discount or 0,
        "image": f"assets/item{new_id}.png",
        "link": a.link.strip(),
        "tags": [t.strip() for t in a.tags.split(",") if t.strip()],
    }
    items.append(item)
    data["updated"] = a.date
    save(data)
    print(f"추가 완료: #{new_id:03d} {item['short']} · {a.price:,}원 → {dst.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
