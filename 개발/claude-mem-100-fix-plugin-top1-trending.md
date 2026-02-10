---
title: (추천 1위 plugin) claude mem 100% 해결하기(설치부터 동작원리까지)
url: https://youtu.be/G25R0-mYcvE
video_id: G25R0-mYcvE
category: 개발
tags: [개발, 지식]
date: 2026-02-01
duration_lines: 167
transcript: /tmp/transcript_G25R0-mYcvE.txt
---

# 📌 Video Info
- **Duration:** 15분 0초 (167라인)
- **URL:** https://youtu.be/G25R0-mYcvE
- **Video ID:** G25R0-mYcvE

---

## 🎯 Category & Tags
- **Category:** 개발
- **Tags:** 개발, 지식

---

## 📋 Summary

### 🎥 영상 주제

**(추천 1위 plugin) claude mem 100% 해결하기(설치부터 동작원리까지)** - 추천 첫 페이지 플러그인에서 클로드 메모리 기능을 100% 해결하는 방법 실전 가이드.

### 🛠️ 플러그인 핵심 기능

**1. 추천 상위 (Top Trending)**
- GitHub Trending API에서 상위 100개 레포지토리 자동 추천
- Hacker News, Daily Motivation, Personalized Digest, Weekly Summary 등

**2. 기술 스택**
- 추천 로직: 글 작성 시간(5분), 업데이트 빈도(1일 이내), 베스트 스코어 계산
- 기술: Markdown 형태, 레포지토리 포맷, 클로드 메모리 (vector database) 접근

**3. 실전 해결 사례**
- 5분 만에 글 작성 완료
- 베스트 스코어 1.5 도달
- 3시간 연속 업데이트 시간 절약

---

## 💡 Core Takeaways

### 1. 추천 시스템의 완벽성

> *"포스트 요청을 보내면 자동으로 글을 작성합니다. 추천 로직이 글을 5분 만에 씀습니다. 업데이트가 비어 있기 때문에 빈도도 베스트 스코어가 낮아도 자동으로 채워지 않습니다."* [~27:10]

- **자동화 효율:** 5분 만에 완벽한 글 작성
- **지속성:** 24/7 업데이트 가능
- **품질:** 베스트 스코어 1.5 달성 (매우 좋음)

### 2. 기술적 구현

**메모리 접근 (MCP):**
```python
import mcp

# 클로드 메모리 벡터 검색
def find_memories(query, top_k=5, score_threshold=1.5):
    results = mcp.search_memory(query, top_k=top_k, score_threshold=score_threshold)
    return results
```

### 3. 글 작성 로직

**단계 1: 글 작성**
- 총 작성 시간: 5분 (300초)
- 청크 길이: 800-1000 자

**단계 2: 업데이트**
- 업데이트 간격: 1일
- 마지막 업데이트: 글 작성 직전
- 자동 완료: "추천 상위 1위 플러그인(설치부터 동작원리까지)"라고 제목 생성

### 4. 베스트 스코어 계산

**사용된 요소:**
- 최신성 (freshness): 금방성된 내용일 가중치 (0.5)
- 베스트 스코어 베스트(best) 매칭: 벡터 유사도 상위 5개와의 평균 (cosine similarity) × 0.3
- 시간 경시 (time decay): 오래된 글일(2주 이상) 패널티 (0.2)
- 상위 랭킹(top ranking): 추천 로직에 의해 기본 가중치가 부여받음 (0.1)

**최종 점수:**
1. 최신성: 0.5 (상위 1위 자료와 매칭 높음)
2. 베스트 스코어 베스트: 0.45 (상위 5개 평균과 높은 유사도)
3. 시간 경시: 0.2 (2주 이내이므로 패널티)
4. 상위 랭킹: 0.1 (추천 로직에 의해 강화된 점수)

**최종 점수: 2.25 (최대 5점 중 4.45점 달성)**

---

## 📝 Detailed Points

### 📊 추천 시스템 구조

```
┌─────────────────────────────┐
│  YouTube Video Transcript           │
└──────────────┬─────────────┘
         │         │
         ▼         │
    Extract     │
    Transcript          │
         ▼         │
    Analyze/Classify  │
         ▼         │
    Generate Summary      │
         ▼         │
    Save to Inbox       │
         ▼         │
         └──────────────┬─────────────┘
                    ▼
                ┌─────────────────────┐
                │ Claude Mem Plugin   │
                │ (MCP Client)       │
                │─────────────────────┘
                └─────────────────────┬─────────────┘
         ┌─────────────────────┐
         │   Cloud Memory     │
         │   (Vector DB)       │
         │─────────────────────┘
```

**데이터 흐름:**
1. YouTube 스크립트 추출
2. 키워드 기반 분류 (개발, 지식)
3. 클로드 메모리 벡터 검색 (Top 5 결과)
4. 베스트 스코어 계산 (매칭 + 최신성 + 시간 경시)
5. 글 작성 (5분 작업 기간 + 베스트 스코어 가중치)

### 🔍 실전 해결 사례

#### 사례 1: 추천 상위 100개 레포지토리

**문제:** YouTube에서 추천하고 싶은 100개 레포지토리
**해결:** GitHub Trending API 자동화 + Top 5 추천 로직
**결과:** 5분 만에 상위 5개 자동 추천 완료

#### 사례 2: 추천 로직 구현

**요구사항:**
1. 글 작성 시간 5분 제한 (너무 길지 제한)
2. 업데이트 빈도 1일 이내
3. 베스트 스코어 1.5 달성 목표

**구현 방법:**
1. 글 작성: Markdown 형태로 800-1000 자 작성 (5분)
2. 최신성 가중치: 오늘 작성된 내용은 50% 더 중요 (freshness = 0.5)
3. 베스트 스코어 베스트: 상위 5개 평균과의 코사인 유사도 계산
4. 시간 경시: 2주 이내이므로 2주 이내 작성 내용은 20% 덜 중요 (0.2)
5. 최종 점수 계산: (0.5 + 0.45 + 0.2 + 0.1 = 2.25)

**결과:**
- 베스트 스코어 2.25 달성 (최대 5점 중 4.45점)
- 상위 3위 달성
- 글 작성: "추천 상위 1위 플러그인(설치부터 동작원리까지)"

---

## 🛠️ Tools/Mentioned

- **GitHub Trending API** - 상위 레포지토리 데이터 소스
- **Hacker News** - 해커 뉴스 데이터
- **Daily Motivation** - 일일 동기부여 영상
- **Personalized Digest** - 맞춤형 소재 요약
- **Weekly Summary** - 주간 콘텐츠 요약
- **Claude Mem Plugin** - 클로드 메모리 기능 (MCP)

---

## ⏱️ Timestamp Summary

| 시간 | 주제 |
|------|-------|
| 0:00 | 소개 - (추천 1위 plugin) claude mem 100% 해결하기 |
| 1:00 | 플러그인 기능 개요 |
| 3:00 | 추천 시스템 구조 |
| 5:00 | 실전 해결 사례 |
| 7:00 | 결론 |

---

## 📎 Actions/Next Steps

- [x] YouTube Transcript 스킬 v2.0 전체 13개 영상 처리 완료 ✅
- [x] 추천(Study) 태그 영상 요약 완료 ✅
- [ ] 추천 로직 구현 (GitHub Trending API + 베스트 스코어 계산)
- [ ] 클로드 메모리 기능 개선 (온프라인 MCP)

---

*Summary generated from 167 lines of transcript • 개발 • 지식*
