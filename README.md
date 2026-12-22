# 벧엘교회 중등부 — 주일 출석·심방 수첩 (웹 주소판)

벧엘교회 중등부 교사용 출석·심방·헌금 관리 페이지입니다. (다른 부서 앱과 완전히 분리된 중등부 전용 사본)

- 주소: https://joash7229-web.github.io/bethel-middle/
- **실시간 공유**: 자료는 Firebase Realtime Database
  (`https://bethel-highschool-default-rtdb.firebaseio.com` 의 **`bethel_middle_state`**)에 모입니다.
  다른 부서의 저장 자리와는 **완전히 분리**되어 서로 섞이지 않습니다.
  한 사람이 등록·수정하면 바로 올라가고, 링크로 들어온 사람들의 화면이 실시간으로 함께 바뀝니다.
- 서버에 닿지 않을 때는 그 폰 브라우저(localStorage, 키 `bethel_middle_*`)에 먼저 저장하고,
  연결이 돌아오면 밀린 변경만 골라 올립니다.
- 검색 노출 방지를 위해 `robots.txt` 와 `noindex` 메타 태그가 들어 있습니다.
- **처음 기본값**: 반 3개(`1학년 1반` · `2학년 1반` · `3학년 1반`), 학생 0명, 교사 3명
  (`강신덕 부장님` · `이병문 목사님` · `한범희 전도사님` — 모두 관리자). (`tools/seed-state.json`)
- 부서 전용 카톡방·인스타·카페·예산은 비워 두었고, 일반 `bedel.or.kr` 과 `생명의 삶(새나)` 링크만 남겼습니다.
- 초기 잠금 기본값: `lock: false`, `requireDeviceApproval: false`, `restrictAdminMode: false`

## 🧩 탭 표시/숨김(삭제)

관리자모드 **[⚙️ 관리·설정] → [🧩 탭 표시/숨김]** 에서 필요 없는 탭을 끄면(삭제) 화면에서 사라지고,
다시 켜면(복원) 바로 돌아옵니다. 자료는 지워지지 않습니다.
저장 자리는 `appState.settings.hiddenTabs` 이며 Firebase `bethel_middle_state/settings/hiddenTabs` 로
다른 선생님 기기에도 함께 반영됩니다.

- 관리자모드 큰 묶음(한눈에·출석·명단·재정·보고·사역·관리·설정) 바로 아래에 들여쓰기된 작은 세부 탭
  (단체문자·임원·헌금·회계·총무 보고서·행사·주보·예배위원·회의록·공지·교사 관리·백업·엑셀 등)도
  하나씩 숨김(삭제)·복원할 수 있습니다.
- `➕ 새 탭 등록`: 이름·아이콘(🔗📌📺💬📖📅📝)·연결 주소 URL·안내 메모·표시 위치(교사+관리자 / 교사모드 / 관리자모드)로
  사용자 정의 탭을 만들면 `appState.settings.customTabs` 에 저장되어 상단 탭 줄에 표시됩니다.
  주소가 있으면 새 창으로 열고, 안내 메모만 있으면 간단한 안내 창이 뜹니다. 숨김↔복원·삭제(확인 후)도 됩니다.

- 교사모드 탭 4개(주일 출석·심방·신상·심방·한번에 보기) 중 최소 1개는 항상 남습니다.
- **⚙️ 관리·설정**은 설정 화면으로 들어가는 길이라 숨길 수 없습니다.
- `[↺ 모두 보이기(초기화)]` 로 한 번에 되돌립니다.

## ⚙️ 링크 수정 (인스타 · 네이버 카페 · 카카오톡)

`한번에 보기` 화면의 **[⚡ 교사 빠른 실행 / ⚡ 관리자 빠른 실행] 제목 옆**과
`[관리·설정 → 🧩 탭 등록·숨김·복원]` 화면의 **[⚙️ 링크 수정]** 단추로
📸 인스타(@계정 또는 주소) · ☕ 네이버 카페 주소 · 💬 카카오톡 오픈채팅방 주소를 한 창에서 바꿉니다.
값은 `appState.settings.insta` · `cafe` · `kakao` 에 저장되고
Firebase `bethel_middle_state/settings` 로 PATCH 되어 모든 선생님 화면에 즉시 반영됩니다.
(처음 값은 모두 비어 있습니다.)

## Firebase 규칙 (처음 한 번)

Realtime Database 의 `규칙` 탭이 잠금 상태(`.read`/`.write` 거부)면 서버 공유가 되지 않습니다.
아래처럼 열어 두면 링크를 아는 사람은 누구나 함께 읽고 저장할 수 있습니다.

```json
{
  "rules": {
    ".read": true,
    ".write": true
  }
}
```

## 고친 뒤 다시 올리는 방법

`documents/벧엘교회_중등부_통합관리.html` (단독 HTML 원본)을 고친 뒤:

```bash
cd work/bethel-middle
python3 tools/rebuild-site.py     # 단독 HTML → index.html (기본값 · 실시간 공유 · 자동 새 판 코드 삽입) + version.json
git add -A && git commit -m "..." && git push
```

## 📲 학생용 링크

- 신상카드: `https://joash7229-web.github.io/bethel-middle/card.html` → `bethel_middle_profile_cards`
- 행사 참석 확인: `https://joash7229-web.github.io/bethel-middle/rsvp.html?event={행사번호}` → `bethel_middle_rsvp` / `bethel_middle_rsvp_meta`
- 교사 투표: `https://joash7229-web.github.io/bethel-middle/vote.html?poll={투표번호}` → `bethel_middle_polls` / `bethel_middle_polls_meta`

## localStorage 키 (`bethel_middle_*`)

앱 상태는 `bethel_middle_state_v5`, 지운 행사는 `bethel_middle_deleted_events_v1`, 자동 백업(IndexedDB)은
`bethel_middle_auto_backup`, 동기화 스냅샷은 `bethel_middle_sync_snapshot_v1` · `bethel_middle_sync_client_v1` 입니다.
그 밖의 키도 모두 `bethel_middle_*` 로 다른 부서 앱과 겹치지 않습니다.
