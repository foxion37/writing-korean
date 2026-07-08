# Sources

이 레포는 아래 원본 레포를 비교한 뒤 만든 한국어 작성 스킬 패키지입니다. 원본의 목표와 규칙을 그대로 복제하지 않고, Codex에서 쓰기 쉬운 Entry-point Skill 구조로 다시 정리했습니다.

## Upstream References

| Source | License | Snapshot | How It Was Used |
| --- | --- | --- | --- |
| [`itssosunny/im-not-strange-ai`](https://github.com/itssosunny/im-not-strange-ai) | No license assertion from GitHub API | `a087199732ba01cc66fd81b90bb27ba9038de2f7` | 구조와 문제의식을 비교한 참고 자료입니다. 라이선스가 명확하지 않아 코드는 복사하지 않았습니다. |
| [`epoko77-ai/im-not-ai`](https://github.com/epoko77-ai/im-not-ai) | MIT | `14aeb52d13e737beb4e999cb7cb92275d0969689` | 한국어 AI 문체 탐지와 윤문 규칙을 비교한 참고 자료입니다. 이 레포는 더 작은 범위의 작성, 보고, 문서 윤문용 스킬로 재구성했습니다. |

현재 추적 상태는 [`skills/writing-korean/references/upstream-state.json`](skills/writing-korean/references/upstream-state.json)에 저장되어 있습니다.

## Update Tracking

원본 repo 변경은 `scripts/upstream_sync.py`로 확인합니다.

- 상태 파일: [`skills/writing-korean/references/upstream-state.json`](skills/writing-korean/references/upstream-state.json)
- 변경 기록: [`UPSTREAM_UPDATES.md`](UPSTREAM_UPDATES.md)
- 반복 실행: Codex automation `writing-korean-upstream-sync`, 매주 일요일 04:00 Asia/Seoul
- 자동 반영 범위: 원본 head, compare 링크, 검토 기록, 추적 상태
- 검토 후 반영 범위: 새 문체 규칙, 보존 규칙, 문장부호 규칙, Entry-point Skill 구조 변경

자동화는 원본 파일을 통째로 복사하지 않습니다. `itssosunny/im-not-strange-ai`는 GitHub API 기준 라이선스가 명확하지 않고, `writing-korean`은 작은 한국어 작성 스킬로 범위를 줄였기 때문입니다.

## Cover Image

커버 이미지는 Codex의 `$imagegen` 기반 이미지 생성으로 만들었습니다.

- 최종 파일: `assets` 디렉터리의 `cover.png`
- 이미지 방향: 한지 질감, 수묵 산수, 매화, 자개 느낌을 배경으로 두고, `라이팅-코리안`을 한글 붓글씨처럼 크게 배치
- 보조 문구: `writing-korean`

## Scope

`writing-korean`은 한국어 표현을 자연스럽게 다듬는 도구입니다. AI 탐지 우회, 사실 변경, 과장된 마케팅 문구 생성, 라이선스가 불명확한 원본 코드 복사를 목표로 하지 않습니다.
