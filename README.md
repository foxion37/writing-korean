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

## 커버 이미지

커버 이미지는 Codex의 `$imagegen` 기반 이미지 생성으로 만들었습니다. 요청한 방향은 한글 붓글씨 느낌의 `라이팅-코리안`을 화면 가득 배치하고, 아래에 `writing-korean`을 작게 넣는 것이었습니다. 생성 원본은 로컬 생성 이미지 폴더에 남겨 두고, 이 레포에는 최종본만 `assets` 디렉터리에 포함했습니다.
