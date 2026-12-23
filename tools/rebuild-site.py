#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""중등부 단독 HTML(documents/벧엘교회_중등부_통합관리.html) → 웹 주소판 index.html + version.json + manifest.json.\n\n사용법: python3 tools/rebuild-site.py [--source <단독 HTML 경로>]\n"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
WORKSPACE = os.path.dirname(os.path.dirname(SITE))
STANDALONE = os.environ.get('MIDDLE_STANDALONE') or os.path.join(WORKSPACE, 'documents', '벧엘교회_중등부_통합관리.html')
HTML = os.path.join(SITE, 'index.html')
TOOLS = os.path.join(SITE, 'tools')
SEED_JSON = os.path.join(TOOLS, 'seed-state.json')
VERSION_JSON = os.path.join(SITE, 'version.json')
APP_BUILD = '2026-12-23 12:15'

CLASSES = [
    {"id": "cls_g3_1", "grade": "3학년", "code": "1반", "name": "1반", "teacher": "", "teacherPhone": ""},
    {"id": "cls_g2_1", "grade": "2학년", "code": "1반", "name": "1반", "teacher": "", "teacherPhone": ""},
    {"id": "cls_fr_1", "grade": "1학년", "code": "1반", "name": "1반", "teacher": "", "teacherPhone": ""},
]
TEACHERS = [
    {"id": "tch_ksd_0001", "name": "강신덕 부장님", "role": "부장", "roles": ["부장"], "classId": "", "phone": "010-9140-5255", "birth": "", "memo": "", "isAdmin": True},
    {"id": "tch_mxoogywj_wh5r", "name": "이병문 목사님", "role": "목사", "roles": ["목사"], "classId": "", "phone": "010-7791-8806", "birth": "", "memo": "", "isAdmin": True},
    {"id": "tch_hbh_0001", "name": "한범희 전도사님", "role": "전도사", "roles": ["전도사"], "classId": "", "phone": "010-4166-2172", "birth": "", "memo": "", "isAdmin": True},
]
TAB_ORDER = ['attendance', 'pastor', 'visitation', 'students', 'sms', 'events', 'bulletins', 'officers', 'chat',
             'teachers', 'meetings', 'announcements', 'offerings', 'ledger', 'duty', 'report', 'export']

SEED = {
    "deptName": "벧엘교회 중등부",
    "hiddenTabs": [],
    "classes": CLASSES,
    "students": [],
    "attendance": {},
    "visitations": [],
    "teacherVisitations": [],
    "events": [],
    "announcements": [],
    "notice": None,
    "teachers": TEACHERS,
    "teacherAttendance": {},
    "meetings": [],
    "offerings": [],
    "evangelism": [],
    "bulletins": [],
    "ledger": [],
    "duty": [],
    "budgets": {},
    "budgetPlans": {},
    "carryovers": {},
    "reportNotes": {},
    "polls": [],
    "classNotes": [],
    "tabOrder": TAB_ORDER,
    "mediaGallery": [],
    "instaProfile": "",
    "cafeUrl": "",
    "prayerRequests": [],
    "lastTeacherName": "",
    "settings": {"requireDeviceApproval": False, "restrictAdminMode": False, "hiddenTabs": [], "customTabs": [], "nonHomeroomHomeTab": "overview"},
}

NOINDEX = ('<meta name="robots" content="noindex, nofollow, noarchive, nosnippet" />\n'
           '<meta name="googlebot" content="noindex, nofollow, noarchive, nosnippet" />\n')

SEED_TAG_EMPTY = ('<!-- 웹 주소 기본 화면의 기본값 : 중등부 기본값 (학생 0명 · 교사 3명 · 반 3개) — '
                  'tools/seed-state.json · tools/bake-seed.py 로 다시 채운다 -->\n'
                  '<script type="application/json" id="seed-state">{}</script>\n\n')

MARK_CONST_ANCHOR = "const DELETED_EVENTS_KEY = 'bethel_middle_deleted_events_v1';"
MARK_CONST_ADD = ("\n/* 웹 주소판 : 이 폰에서 중등부 기본값을 한 번 채웠는지 적어 두는 칸 */\n"
                  "const SEED_MARK_KEY = 'bethel_middle_web_seed_applied_v2';")

LOAD_SAVED_OLD = """          polls: normalizePolls(parsed.polls),
          pastorComments: normalizePastorComments(parsed.pastorComments),
          classNotes: normalizeClassNotes(parsed.classNotes),
          tabOrder: normalizeTabOrder(parsed.tabOrder),
          mediaGallery: normalizeMediaGallery(parsed.mediaGallery),
          instaProfile: normalizeInstaProfile(parsed.instaProfile),
          cafeUrl: normalizeCafeUrl(parsed.cafeUrl),
          lifeUrl: normalizeLifeUrl(parsed.lifeUrl),
          prayerRequests: normalizePrayerRequests(parsed.prayerRequests),
          deletedEvents: deletedEvents,
          lastTeacherName: parsed.lastTeacherName || '',
          security: normalizeSecurity(parsed.security),
          settings: normalizeSettings(parsed.settings),
          deviceApprovals: normalizeDeviceApprovals(parsed.deviceApprovals)
        };
        saveState();
        return;
      }
    } catch (e) { /* 저장값이 깨졌으면 기본값으로 시작 */ }
  }
  const freshDeleted = readDeletedEventsKey();"""
LOAD_SAVED_NEW = LOAD_SAVED_OLD.replace("        saveState();\n        return;\n      }\n    } catch (e) { /* 저장값이 깨졌으면 기본값으로 시작 */ }\n  }\n  const freshDeleted = readDeletedEventsKey();",
                                        "        mergeSeedOnce(appState);\n        saveState();\n        return;\n      }\n    } catch (e) { /* 저장값이 깨졌으면 기본값으로 시작 */ }\n  }\n  const freshDeleted = readDeletedEventsKey();")

FRESH_OLD = """  const freshDeleted = readDeletedEventsKey();
  localStateLite = false;
  appState = {
    deptName: DEFAULT_DEPT_NAME,
    hiddenTabs: [],
    classes: createInitialClasses(),
    students: createInitialStudents(),
    attendance: {},
    visitations: [],
    teacherVisitations: [],
    events: filterByTombstones(createInitialEvents(), freshDeleted),
    announcements: createInitialAnnouncements(),
    notice: null,
    teachers: createInitialTeachers(),
    teacherAttendance: {},
    meetings: [],
    offerings: [],
    evangelism: [],
    bulletins: [],
    ledger: [],
    duty: [],
    budgets: {},
    budgetPlans: {},
    carryovers: {},
    reportNotes: {},
    polls: [],
    pastorComments: [],
    classNotes: [],
    tabOrder: TAB_ORDER_DEFAULT.slice(),
    mediaGallery: [],
    instaProfile: '',
    cafeUrl: '',
    prayerRequests: [],
    deletedEvents: freshDeleted,
    lastTeacherName: '',
    security: normalizeSecurity(null)
  };
  saveState();
}"""
FRESH_NEW = """  const freshDeleted = readDeletedEventsKey();
  localStateLite = false;
  appState = buildSeedState(freshDeleted);
  markSeedApplied();
  saveState();
}"""

RESET_OLD = """      LEGACY_KEYS.forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} });
    } catch (e) { /* 무시 */ }
    loadState();"""
RESET_NEW = """      LEGACY_KEYS.forEach(function (k) { try { localStorage.removeItem(k); } catch (e) {} });
    } catch (e) { /* 무시 */ }
    appState = buildFactoryState(readDeletedEventsKey());
    markSeedApplied();
    saveState();"""

BOOT_TRIGGER = ("if (document.readyState === 'loading') document.addEventListener"
                "('DOMContentLoaded', boot);")
SYNC_MARKER = "/* ===== Firebase 실시간 공유 ===== */"
AUTO_MARKER = "/* ===== 새 판 자동 반영 ===== */"

ICONS_START = "<!-- ICONS:BEGIN -->"
ICONS_END = "<!-- ICONS:END -->"
SITE_ICON_FILES = ["favicon-32.png", "icon-192.png", "icon-512.png", "apple-touch-icon.png", "manifest.json"]

MANIFEST = {
    "name": "벧엘교회 중등부",
    "short_name": "벧엘교회 중등부",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": "#1e293b",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
    ],
}


def replace_once(text, old, new, what):
    if old not in text:
        raise SystemExit("실패 — %s 자리를 찾지 못했습니다." % what)
    if text.count(old) != 1:
        raise SystemExit("실패 — %s 자리가 여러 곳입니다." % what)
    return text.replace(old, new, 1)


def apply_site_icons(html):
    i = html.find(ICONS_START)
    j = html.find(ICONS_END)
    if i < 0 or j < 0 or j < i:
        raise SystemExit("실패 — 아이콘 묶음(ICONS:BEGIN/END) 자리를 찾지 못했습니다.")
    j += len(ICONS_END)
    block = html[i:j]
    svg_line = ""
    for line in block.split("\n"):
        if 'rel="icon" type="image/svg+xml"' in line:
            svg_line = line
            break
    missing = [f for f in SITE_ICON_FILES if not os.path.exists(os.path.join(SITE, f))]
    if missing:
        raise SystemExit("실패 — work/bethel-middle 에 아이콘 파일이 없습니다: " + ", ".join(missing))
    new_block = "\n".join([
        '<!-- ICONS:BEGIN (웹 주소판 : 홈 화면 아이콘은 같은 폴더의 아이콘 파일을 가리킨다) -->',
        svg_line,
        '<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />',
        '<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png" />',
        '<link rel="icon" type="image/png" sizes="512x512" href="icon-512.png" />',
        '<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png" />',
        '<link rel="manifest" href="manifest.json" />',
        ICONS_END,
    ])
    return html[:i] + new_block + html[j:]


def main():
    global STANDALONE
    import sys
    if '--source' in sys.argv:
        STANDALONE = sys.argv[sys.argv.index('--source') + 1]
    print('원본:', STANDALONE)
    html = open(STANDALONE, encoding='utf-8').read()
    code = open(os.path.join(TOOLS, 'web-seed-code.js'), encoding='utf-8').read()
    sync_js = open(os.path.join(TOOLS, 'firebase-sync.js'), encoding='utf-8').read()
    auto_js = open(os.path.join(TOOLS, 'auto-refresh.js'), encoding='utf-8').read()

    # seed-state.json + manifest.json
    with open(SEED_JSON, 'w', encoding='utf-8') as f:
        json.dump(SEED, f, ensure_ascii=False, indent=1)
        f.write('\n')
    payload = json.dumps(SEED, ensure_ascii=False, separators=(',', ':'))
    payload = payload.replace('</', '<\\/').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    with open(os.path.join(SITE, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(MANIFEST, f, ensure_ascii=False, indent=2)
        f.write('\n')

    # 1) noindex
    if 'noindex' not in html:
        anchor = '<meta name="color-scheme" content="light only" />\n'
        html = replace_once(html, anchor, anchor + NOINDEX + '\n', 'noindex 메타 자리')

    # 2) 기본값 블록
    marker = '<!-- 웹 주소 기본 화면의 기본값'
    if marker not in html:
        anchor = ('<button type="submit" class="btn btn-green">전도 기록 저장</button>\n      </div>\n    </form>\n'
                  '  </div>\n</div>\n\n<script>')
        html = replace_once(html, anchor, anchor.replace('\n\n<script>', '\n\n' + SEED_TAG_EMPTY + '<script>'),
                            '기본값 블록 자리')
    # fill seed
    pattern = re.compile(r'(<script type="application/json" id="seed-state">)(.*?)(</script>)', re.S)
    if not pattern.search(html):
        raise SystemExit('seed-state 블록이 없습니다.')
    html = pattern.sub(lambda m: m.group(1) + payload + m.group(3), html, count=1)

    # 3) 표식 상수
    if 'SEED_MARK_KEY' not in html:
        html = replace_once(html, MARK_CONST_ANCHOR, MARK_CONST_ANCHOR + MARK_CONST_ADD, '표식 상수 자리')

    # 4) 기본값 코드 묶음
    if 'function buildSeedState(' not in html:
        html = replace_once(html, 'function loadState() {', code + 'function loadState() {', '기본값 코드 자리')

    # 5) loadState · 전체 초기화
    html = replace_once(html, LOAD_SAVED_OLD, LOAD_SAVED_NEW, '저장값 읽기(합치기) 자리')
    html = replace_once(html, FRESH_OLD, FRESH_NEW, '기본 화면 만들기 자리')
    html = replace_once(html, RESET_OLD, RESET_NEW, '전체 초기화 자리')

    # 6) Firebase 실시간 공유
    if SYNC_MARKER not in html:
        html = replace_once(html, BOOT_TRIGGER, sync_js + '\n' + BOOT_TRIGGER, '실시간 공유 코드 자리')

    # 7) 새 판 자동 반영
    if AUTO_MARKER not in html:
        html = replace_once(html, BOOT_TRIGGER, auto_js + '\n' + BOOT_TRIGGER, '새 판 자동 반영 코드 자리')

    # 8) 홈 화면 아이콘
    html = apply_site_icons(html)

    with open(HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    with open(VERSION_JSON, 'w', encoding='utf-8') as f:
        json.dump({"build": APP_BUILD}, f, ensure_ascii=False)
        f.write('\n')
    print('index.html 생성:', len(html), 'chars · version', open(VERSION_JSON).read().strip())


if __name__ == '__main__':
    main()
