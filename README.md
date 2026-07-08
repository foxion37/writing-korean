<p align="center">
  <img src="assets&#47;cover.png" alt="라이팅-코리안 cover" width="820">
</p>

# writing-korean

`writing-korean`은 한국어 문장을 자연스럽게 쓰고 다듬는 스킬 묶음입니다. 목적은 AI 탐지 우회가 아니라, 의미와 사실을 지키면서 번역투, 피동 남용, 딱딱한 보고 문체, 불필요한 장식을 줄이는 것입니다.

## 들어 있는 스킬

| Entry-point Skill | 용도 |
| --- | --- |
| `writing-korean` | 일반 한국어 초안 작성, 윤문, 톤 조정 |
| `writing-korean-report` | 최종 보고, 자동화 보고, 상태 공유 문장 윤문 |
| `writing-korean-doc` | README, 정책 문서, 핸드오프, Markdown 문서 윤문 |
| `writing-korean-redo` | 사용자의 피드백에 맞춰 이전 윤문 결과 다시 수정 |

## 사용 방법

Codex에서는 필요한 스킬을 직접 부릅니다.

```text
$writing-korean
아래 문장을 자연스럽게 다듬어줘:

[초안]
```

```text
$writing-korean-report
아래 최종 보고를 비개발자도 이해하기 쉽게 다듬어줘:

[보고문]
```

```text
$writing-korean-doc
README의 한국어 문장만 자연스럽게 다듬어줘. 명령어와 경로는 그대로 둬.
```

```text
$writing-korean-redo
방금 결과를 더 짧고 단호하게 다시 써줘. 파일 경로와 검증 결과는 바꾸지 마.
```

로컬 SSOT 환경에서는 `skill-add`로 설치합니다.

```bash
skill-add https://github.com/foxion37/writing-korean.git
```

직접 클론해서 검토하려면 다음처럼 받습니다.

```bash
git clone https://github.com/foxion37/writing-korean.git
cd writing-korean
```

## 실제로 고치는 부분

이 README의 한국어 설명은 `writing-korean-doc` 규칙으로 다듬었습니다. 이 스킬은 문장을 더 그럴듯하게 꾸미는 도구가 아니라, 의미를 보존한 채 한국어 표현만 정리하는 도구입니다.

| 대상 | 수정 방식 | 예시 |
| --- | --- | --- |
| 번역투 | 목적격 조사와 자연스러운 서술로 바꿉니다. | `AI 기술을 통해 효율을 높일 수 있다.` -> `AI로 효율을 높일 수 있다.` |
| 피동 남용 | 행위자와 동작이 분명하면 능동형으로 바꿉니다. | `AI에 의해 생성된 문장` -> `AI가 만든 문장` |
| 명사형 문장 | 늦게 나오는 동사를 앞당기고, 불필요한 명사화를 줄입니다. | `중요한 의미를 가지고 있습니다.` -> `의미가 있습니다.` |
| 접속사 남발 | `결론적으로`, `또한`, `따라서`, `이를 통해`처럼 흐름을 무겁게 만드는 표현을 줄입니다. | `결론적으로, 이 작업은 필요합니다.` -> `이 작업은 필요합니다.` |
| 보고 문체 | 실패, 보류, 검증 결과를 숨기지 않고 짧게 정리합니다. | `일부 검증이 수행되지 않았습니다.` -> `일부 검증은 실행하지 못했습니다.` |
| 문장부호 | 긴 줄표는 쓰지 않고, 나열에는 쉼표를 우선합니다. | `설정, 검증, 배포`처럼 씁니다. |

반대로 아래 항목은 바꾸지 않습니다.

- 코드, 명령어, 파일 경로, URL, 환경 변수
- 날짜, 시간, 수치, 단위, 브랜치명, 커밋 id
- 승인 상태, 완료 상태, 차단 사유, 실패한 테스트, 건너뛴 검증
- 직접 인용, 고유명사, 제품명, 모델명, 오류 문자열

## 작동 워크플로우

1. 사용자의 요청을 보고 네 Entry-point Skill 중 하나를 고릅니다.
2. 공통 규칙인 [`skills/writing-korean/references/rules.md`](skills/writing-korean/references/rules.md)를 먼저 읽습니다.
3. 고유명사, 수치, 날짜, 명령어, 경로, URL, 승인 상태처럼 바꾸면 안 되는 값을 보호 대상으로 표시합니다.
4. 한국어 문장만 다듬습니다. 사실, 판단, 검증 상태는 새로 만들거나 지우지 않습니다.
5. 번역투, 피동 남용, 명사형 표현, 접속사 남발, 문장부호를 확인합니다.
6. 마지막에 보호 대상이 바뀌지 않았는지, 실패나 불확실성이 숨겨지지 않았는지 다시 확인합니다.
7. 결과를 반환합니다. 문서 편집이면 `git diff --check`로 공백 오류도 확인합니다.

## 핵심 규칙

1. 의미, 사실, 범위, 승인 상태, 완료 상태, 검증 상태를 바꾸지 않습니다.
2. 코드, 명령어, 경로, URL, 환경 변수, 식별자, 브랜치명, 커밋 id, 날짜, 시간, 수치, 단위, 고유명사, 제품명, 모델명, 오류 문자열, 직접 인용은 그대로 둡니다.
3. 원문에 없는 사실, 약속, 원인, 확신을 추가하지 않습니다.
4. 실패한 테스트, 건너뛴 검증, 불확실성, 막힌 지점을 숨기지 않습니다.
5. 긴 줄표 문자는 쓰지 않습니다. 구분이 필요하면 `:`를 우선 쓰고, 꼭 필요할 때만 `-`를 씁니다.
6. 나열과 구분에는 기본적으로 `,`를 씁니다. 가운데점 `·`은 동등한 조건의 명사를 강조해서 나열할 때만 씁니다.

세부 규칙은 [`skills/writing-korean/references/rules.md`](skills/writing-korean/references/rules.md)에 있습니다.

## 출처

이 스킬은 아래 두 레포를 비교한 뒤, 한국어 문장 작성과 윤문에 필요한 규칙만 작게 재구성한 것입니다.

- [`itssosunny/im-not-strange-ai`](https://github.com/itssosunny/im-not-strange-ai)
- [`epoko77-ai/im-not-ai`](https://github.com/epoko77-ai/im-not-ai)

기준 커밋과 적용 범위는 [`SOURCES.md`](SOURCES.md)에 정리했습니다.

## 업데이트 추적

원본 레퍼런스 repo의 최신 head는 [`skills/writing-korean/references/upstream-state.json`](skills/writing-korean/references/upstream-state.json)에 저장합니다. 변경 기록은 [`UPSTREAM_UPDATES.md`](UPSTREAM_UPDATES.md)에 남깁니다.

자동화는 매주 일요일 04:00 Asia/Seoul에 `scripts/upstream_sync.py`를 실행합니다.

```bash
python3 scripts/upstream_sync.py --commit --push
```

자동화가 하는 일은 다음과 같습니다.

1. `itssosunny/im-not-strange-ai`, `epoko77-ai/im-not-ai`의 `main` head를 확인합니다.
2. 저장된 head와 달라졌으면 `upstream-state.json`을 갱신합니다.
3. 이전 head, 새 head, GitHub compare 링크를 `UPSTREAM_UPDATES.md`에 기록합니다.
4. 변경이 있으면 커밋하고 `origin/main`으로 푸시합니다.

원본의 새 규칙을 스킬 본문에 그대로 복사하지는 않습니다. 라이선스가 명확하지 않은 자료가 있고, 이 레포의 목적은 더 작은 한국어 작성 스킬이기 때문입니다. 원본 변경은 자동으로 기록하고, 실제 규칙 채택은 `writing-korean`의 보존 규칙과 충돌하지 않는지 검토한 뒤 반영합니다.

## 커버 이미지

커버 이미지는 Codex의 `$imagegen` 기반 이미지 생성으로 만들었습니다. 요청한 방향은 한글 붓글씨 느낌의 `라이팅-코리안`을 화면 가득 배치하고, 아래에 `writing-korean`을 작게 넣는 것이었습니다. 생성 원본은 로컬 생성 이미지 폴더에 남겨 두고, 이 레포에는 최종본만 `assets` 디렉터리에 포함했습니다.
