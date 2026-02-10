---
title: Google's anti-gravity can now clone and edit videos
url: https://youtu.be/lsm3LvwhR48
video_id: lsm3LvwhR48
category: 마케팅
tags: [마케팅, 강의]
date: 2026-02-01
duration_lines: 970
transcript: /tmp/transcript_lsm3LvwhR48.txt
---

# 📌 Video Info
- **Duration:** 61분 14초 (970 lines)
- **URL:** https://youtu.be/lsm3LvwhR48
- **Video ID:** lsm3LvwhR48

---

## 🎯 Category & Tags
- **Category:** 마케팅
- **Tags:** 마케팅, 강의

---

## 📋 Summary

### 🎥 영상 주제

**Google Anti-Gravity**를 사용하여 광고/마케팅 영상을 클로닝/편집하는 방법 및 크리에이티브 AI 에이전트 설정 가이드

### 🛠️ Anti-Gravity의 핵심 구조

**두 가지 필수 요소:**
1. **파일 공유** (왼쪽) - 에이전트와 작업할 파일들
2. **메시징 통신** (오른쪽) - 에이전트와 대화 및 작업 지시

### 📂 4단계 클로닝 워크플로우

#### 1️⃣ 폴더 구조 설정
- AI 에이전트가 직접 생성
- `inputs/` - 참고 영상/사진 업로드
- `outputs/` - 최종 영상 저장
- `tools/` - 생성 모델들 (Nano Banana Pro, Cling 2.6)
- `agent/` - 에이전트 스킬/지침 저장

#### 2️⃣ 영상 분석 도구 개발
- **SEAL CAM 프레임워크** 적용: Subject, Environment, Action, Lighting, Camera
- Python 스크립트 자동 생성 - 영상 분석 도구

#### 3️⃣ 프롬프트 생성
- 분석 기반 프롬프트 생성
- Image prompt (시작 프레임 생성)
- Video prompt (Cling 2.6으로 애니메이션)
- **Airtable 연동 권장** (무료) - 시각적 데이터 관리

#### 4️⃣ 최종 영상 생성
- 각 장면별 새로운 이미지 생성
- Cling 2.6으로 애니메이션
- 클립들을 연결하여 최종 영상 완성

### 🔑 API 키 설정
- **Gemini API** - 영상 분석/생성
- **Airtable API** - 데이터 관리 (선택)
- `.env` 파일에 안전하게 저장

### 💰 비용 효율 - 모델 선택
| 모델 | 특징 | 추천 상황 |
|------|--------|-----------|
| Claude Opus 4.5 | 고품질 | 사용 중 |
| Claude Sonnet 4.5 | 저렴함 | 무료 사용 시 |
| Gemini Flash | 가장 저렴함 | 예산 제한 |
| GPT-4o | 오픈 소스 | 가장 저렴 |

### 🎬 실제 데모
- **예시 1: Balenciaga 광고 클로닝** - 커피 컵을 티(T) 제품으로 대체
- **예시 2: Boss 가방 광고** - 가방을 Mischief 레드 부트로 대체, 로고 삽입

### ✨ 주요 기능
1. **다중 에이전트 스폰** - 병렬 작업 가능
2. **에이전트 템플릿** - 미리 구성된 세팅 공유
3. **실시간 수정** - 피드백 즉시 반영
4. **자동화** - 폴더 구조, 파일 생성, API 설정 자동화

---

## 💡 Core Takeaways

### 1. Anti-Gravity는 개발자용 도구를 넘어서 AI 에이전트 관리 플랫폼
- 파일 공유 + 메시징 두 가지 핵심 요소
- 비기술자도 사용 가능

### 2. 4단계 워크플로우로 클로닝 시스템 구축
- 폴더 구조 → 영상 분석 도구 → 프롬프트 생성 → 최종 영상
- 각 단계를 자동화하여 재사용 가능

### 3. 비용 효율을 위해 모델 선택이 중요
- 무료 사용 시 Sonnet 4.5나 Gemini Flash 권장
- 프로젝트 요구사항에 따라 적절한 모델 선택

### 4. 에이전트 작업 방식: 새 직원 온보딩과 동일
- 생각 과정 읽지 말고 결과물만 검토
- 로우 리스크 프로젝트에서 승인 자동화

---

## 📝 Detailed Points

**폴더 구조와 자동화**
- AI 에이전트가 직접 폴더 구조 생성
- `inputs/`, `outputs/`, `tools/`, `agent/` 디렉토리
- 사용자가 직접 만들 필요 없음

**영상 분석**
- SEAL CAM 프레임워크 사용 (Subject, Environment, Action, Lighting, Camera)
- Python 스크립트로 자동 분석 도구 생성
- Gemini API 필요

**Airtable 연동**
- 시각적 데이터 관리를 위한 무료 도구
- 프롬프트, 이미지, 결과물 시각화
- Base ID와 API 키 필요

---

## 🔍 Notable Insights/Quotes
- *"이전: No-code 드래그 앤 드롭에서 노드 연결하고 API 설정하는데 시간 소요"*
- *"이제: AI 에이전트가 모든 것을 자동으로 처리"*
- *"AI 에이전트와의 작업은 새 직원 온보딩과 동일한 패러다임"* - [38:10]
- *"생각 과정을 읽는 것은 극단적인 마이크로매니징"* - [46:00]

---

## 🛠️ Tools/Mentioned
- **Google Anti-Gravity** - AI 에이전트 관리 플랫폼
- **Claude Opus 4.5** - 에이전트 모델
- **Gemini API** - 영상 분석/생성
- **Nano Banana Pro** - 이미지 생성
- **Cling 2.6** - 비디오 애니메이션
- **Airtable** - 시각적 데이터 관리

---

## ⏱️ Timestamp Summary
| Time | Topic |
|------|-------|
| 0:00 | 소개 & Anti-Gravity 데모 (Balenciaga, Boss 광고) |
| 1:20 | 플랫폼 구조 설명 (파일 공유 + 메시징) |
| 5:00 | 폴더 구조 설정 (AI 에이전트가 자동 생성) |
| 9:00 | 영상 분석 도구 개발 (SEAL CAM 프레임워크) |
| 13:00 | 프롬프트 생성 (이미지 + 비디오 프롬프트) |
| 17:00 | Airtable 연동 (시각적 데이터 관리) |
| 21:00 | 최종 영상 생성 (이미지 생성 + 애니메이션) |
| 30:00+ | 다양한 예시 및 팁 |

---

## 📎 Actions/Next Steps
- [x] YouTube Transcript 스킬 v2.0 업그레이드 완료
- [ ] Obsidian vault에 `/Users/user/clawd/youtube-inbox/` 연동
- [ ] Web UI 개발 (Next.js + Tailwind CSS 추천)

---

*Summary generated from 970 lines of transcript • 마케팅 • 강의*
