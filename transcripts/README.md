# YouTube Transcript Fix

## 2026-02-07 - 트랜스크립트 영구 저장 기능 구현

### 문제
- 트랜스크립트가 `/tmp/transcript_X.txt`에 임시 저장됨
- 요약본의 `transcript` 필드에 경로가 제대로 연결되지 않음
- 나중에 트랜스크립트를 찾기 어려움

### 해결
1. **새로운 폴더 생성:** `youtube-inbox/transcripts/`
2. **extract.py 수정:**
   - `--save-to-inbox` 옵션 추가
   - 트랜스크립트를 `youtube-inbox/transcripts/VIDEO_ID.txt`에 저장
   - 저장된 경로 출력

### 사용법
```bash
python extract.py <youtube_url> --save-to-inbox
```

### 예시 출력
```
✅ Extracted 340 lines
📊 Duration: 1560.0s (26.0min)
💾 Saved to inbox: youtube-inbox/transcripts/5z4StBj9qck.txt
📂 Relative path: youtube-inbox/transcripts/5z4StBj9qck.txt
```

### 요약본 frontmatter 예시
```yaml
---
title: Anthropic Opus 4.6 첫 인상
url: https://youtu.be/5z4StBj9qck
video_id: 5z4StBj9qck
category: 개발
tags: [개발, 지식, 강의, 자료]
date: 2026-02-07
duration_lines: 340
transcript: youtube-inbox/transcripts/5z4StBj9qck.txt
---
```

### 다음 단계
- Clawdbot 메인 코드에서 YouTube 링크 처리 시 `--save-to-inbox` 옵션 사용하도록 수정
- 요약본 생성 시 트랜스크립트 경로를 frontmatter에 포함
