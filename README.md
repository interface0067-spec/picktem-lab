# 픽템연구소 — 상품 링크 모음 페이지

유튜브 `@picktem_lab_kr` / 인스타그램 `picktem_lab_kr` 프로필에 걸어 두는 상품 링크 페이지입니다.
영상 속 번호(`#001`, `#002` …)나 상품명으로 상품을 찾아 쿠팡 파트너스 링크로 바로 이동합니다.

- 배포 주소: <https://interface0067-spec.github.io/picktem-lab/>
- GitHub: <https://github.com/interface0067-spec/picktem-lab> (Public, GitHub Pages · main 브랜치 루트)

## 구조

```
index.html          페이지 본체 (검색·정렬·카드 렌더링, 외부 라이브러리 없음)
items.json          상품 데이터 (이 파일만 고치면 페이지가 갱신됨)
assets/             로고·상품 이미지 (item1.png, item2.png …)
scripts/add_item.py 상품 1개 추가 도우미 (번호 자동 부여 + 이미지 변환 + JSON 갱신)
```

## 상품 추가 방법 (매일 3개)

가장 간단한 방법 — 스크립트 사용:

```bash
cd /workspace/repos/picktem-lab
python3 scripts/add_item.py \
  --name "상품 전체 이름(쿠팡 표기 그대로)" \
  --short "카드에 보일 짧은 이름" \
  --price 23890 --list-price 34800 --discount 31 \
  --image /workspace/browser/shorts_item_1-2026-12-12-073841.png \
  --link https://link.coupang.com/a/xxxx \
  --keywords "검색 키워드 나열" --tags "차량용,청소기" \
  --date 2026-12-13
```

- 번호는 기존 최대 번호 + 1 로 자동 부여됩니다 (`#004`, `#005` …).
- 이미지는 `assets/item{번호}.png` 로 변환·저장되므로 원본 경로만 넘기면 됩니다.
- 이미 등록된 링크는 중복 등록되지 않습니다.

직접 고칠 때는 `items.json` 의 `items` 배열 끝에 같은 형식으로 한 항목을 추가하면 됩니다.
페이지는 **번호 내림차순(최신이 맨 위)** 으로 그리므로 배열 순서는 상관없습니다.

항목 형식:

```json
{
  "id": 4,
  "date": "2026-12-13",
  "name": "쿠팡 상품 전체 이름",
  "short": "카드용 짧은 이름",
  "keywords": "검색용 키워드",
  "price": 23890,
  "listPrice": 34800,
  "discount": 31,
  "image": "assets/item4.png",
  "link": "https://link.coupang.com/a/xxxx",
  "tags": ["차량용", "청소기"]
}
```

## 배포

```bash
cd /workspace/repos/picktem-lab
git add -A
git commit -m "상품 추가: #004 ~ #006"
git push
```

`main` 브랜치에 푸시하면 GitHub Pages가 1분 이내 자동 반영합니다.
(페이지는 `items.json` 을 캐시 없이 읽으므로, HTML을 다시 올리지 않아도 상품은 즉시 보입니다.)

## 표기

- 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.
- 상품 가격 및 할인율은 쿠팡 실시간 변동에 따라 달라질 수 있습니다.
