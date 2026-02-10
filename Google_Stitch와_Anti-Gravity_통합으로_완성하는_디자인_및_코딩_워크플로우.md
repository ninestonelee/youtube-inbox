---
title: Google Stitch와 Anti-Gravity 통합으로 완성하는 디자인 및 코딩 워크플로우
url: https://www.youtube.com/watch?v=haBy-Rhkl4g
video_id: haBy-Rhkl4g
category: 개발
tags: [개발, 지식, 소재]
date: 2026-02-09
duration_lines: 782
transcript: youtube-inbox/transcripts/haBy-Rhkl4g.txt
---

# Google Stitch와 Anti-Gravity 통합으로 완성하는 디자인 및 코딩 워크플로우

## 📌 요약

이 영상은 Jack Roberts(남아프리카, 전 기술 스타트업 60,000+ 고객, 현재 7자리 AI 자동화 비즈니스 운영)가 Google의 AI 디자인 도구인 Stitch와 Anti-Gravity를 통합하는 방법을 상세하게 보여줍니다. 두 도구를 결합하면 누구보다 빠르고 아름다운 디자인을 만들 수 있고, 복잡한 작업을 병렬적으로 처리할 수 있습니다. MCP(Model Context Protocol)를 통한 통합 방법도 실제로 시연합니다.

## 🎯 핵심 내용

### 1. 두 도구 소개

**Google Stitch:**
- Google의 1번 디자인 AI 에이전트
- AIdriven UI/UX 디자인 어시스턴트
- 분 단위에서 아름다운 디자인을 분 단위 만들 수 있음
- 이미지와 웹사이트에서 디자인 정체를 즉시 추출 가능
- "3x 모드" - 같은 작업을 정확히 3배 동시에 수행

**Anti-Gravity:**
- Google의 코딩/자동화 도구
- AI로 소프트웨어를 전체 개발, 검증, 배포, 디버깅, 버그 수정 가능
- 단순 프롬프트에서 결과만 나오는 게 아님
- 전체 사이클 전문 업무 지원
- 실시간 진행 상황 공유와 피드백 반영

### 2. Stitch의 핵심 기능

**기본 사용법:**
1. 입력 소스 추가 (이미지 URL, 웹사이트 URL, 텍스트)
2. 원하는 스타일 선택
3. AI가 페이지 단위로 생성
4. 수정, 사용자 정의 커스터마이제이션, 테마, 색상 변경

**특별 기능:**
- **다중 옵션:** 같은 내용으로 3가지 다른 스타일 생성 (A, B, C)
- **스타일 제어:** 폰트, 코너 반경, 색상 등 디자인 요소 세밀 제어
- **페이지별 생성:** 홈페이지, 회원가입, 결제 페이지 등 각각 개별적으로 생성

### 3. Anti-Gravity의 핵심 기능

**전체 프로세스 자동화:**
- 웹 앱 전체 구현 (프론트, 백엔드, 데이터베이스)
- 개별 기능 구현
- 장시간 테스트
- 버그 수정
- CI/CD 파이프라인 자동화 (테스트, 빌드, 배포)

**실시간 피드백:** 
- 진행 사항을 사용자와 계속 공유
- 중간에 피드백을 반영하면서 접근 방식 개선

### 4. Stitch ↔ Anti-Gravity 통합

**MCP (Model Context Protocol)을 통한 연결:**
- Anti-Gravity가 Stitch의 디자인 기능에 접근
- Anti-Gravity가 생성한 코드를 Stitch로 가져오기
- 서로 다른 AI가 정보 공유하면서 협업 가능

**시연 예시 (Glider - Speech to Text 소프트웨어):**
1. **Stitch 단계:**
   - Glider 경쟁사이트 URL 입력
   - 3페이지 웹 앱 요청
   - 스타일 선택 (자신 브랜드)
   - 헤더 이미지, 버튼 애니메이션 추가
   - CTA(Call to Action), 테스티모니얼 추가
   - Fivestar 추천 하단 추가

2. **Anti-Gravity 단계:**
   - 제어 모드(Aentic Mode): "Jack, 이걸 내게 향상시켜 줘"
   - Anti-Gravity가 프롬프트 개선
   - 구현된 앱을 로컬 호스트로 열어달라고 요청
   - GitHub repo 생성 및 푸시 요청

### 5. 워크플로우의 강력

**다중 작업 동시 처리:**
- 여러 작업을 동시에 병렬적으로 처리
- 복잡한 작업을 분해해서 각각 병렬로 처리
- AI 팀으로 조직적 지원 (개발자가 회사 직원처럼 느낌)

**실제 사례 (파이프라인):**
- 파이프라인 빌드 자동화
- 코드 커밋으로 PR 자동 생성
- 빌드 실패 시 원인 추적
- 에러 분석 및 자동 업데이트
- 망가질하지 않는 확인

### 6. 실무 적용

**개발자 워크플로우:**
1. **기본 경로:**
   - IDE에서 코드 작성
   - 바이브 코딩 (AI가 명령을 이해하고 코드 작성)
   - 플랫폼부터 시작해서 이용하기
   - 같이 팀 단위 작업

2. **프로젝트 관리:**
   - 서로 코드를 업로드하고 공유
   - 검토 및 협업
   - CI/CD 자동화

3. **생산성 향상:**
   - 단순 코딩 시간 단축
   - 반복 작업 자동화
   - 빠르게 아이디어 순환 및 배포

**기업 입장:**
- **개발자 채택 (엔터프라이즈 vs 오피):**
  - 엔터프라이즈: 클라우드 코드, 코딩 에이전트 역할 잘 수행, 개발자 그쪽 포지셔닝
  - 오피: 엔터프라이징 입장, 코딩 에이전트, 넓은 범위의 스코프

- **플랫폼 전환 비용:**
  - 특정 AI 사용 시작 시 전체적으로 플랫폼 도입
  - 마치 쿠다(Quanta)에서 레드락(ReadTheDocs)로 바꾸을 때와 같이 비용 전환
  - 그러나 플랫폼 이미 가지고 있으면 더 나은 모델로 바꾸기 어려움

### 7. 벤치마크와 혁신

**실제 성능 중요성:**
- "벤치마크가 안 먹힌다"라는 말이 많이 나옴
- 실제로 써보면 낫더(Nadir)라는 얘기가 매우 중요
- 오피의 딥마인드(DimeMind) 총괄(CTO) 분이랑 인터뷰를 했을 때도 진짜 에이전트 코딩 관련해서 요쪽에서 굉장히 경쟁 심해지질 것 같음

**엔터프라이즈의 강점:**
- **클라우드 코드 안정성:** 업무에서 실제로 써보면 굉장히 안정성 있고 일관성 있게 잘 더 잘 수 있게 지원
- **개발 기본 경로:** IDE에서 코드 작성 → 바이브 코딩 → AI가 명령 이해하고 코딩 → 플랫폼 → 같이 팀 단위로 작업
- **조직적 협업:** 서로 올리고 공유하고 검토하고
- **CI/CD:** 코드 올리면 자동 테스트, 빌드, 배포

**벤치마크 문제:**
- 엔터프라이즈가 코딩 쪽에서 너무 잘 나가고 있음
- 오피는 적자가 많이 나감
- 요즘 오피가 벤치마크처럼 이걸 카운터 프로그래밍이라고 하면서 대형 이벤트를 막 발표
- 이는 어느 한 쪽의 관심을 분산시키려는 전략일 수 있음

### 8. 한국 AI 전략

**오피와 중국:**
- 오피는 단순 모델 성능이 아님, 유통 전략(Platform Strategy)
- 중국은 모델 성능에서 조금 떨어짐다는 게 중요한 게 아님
- DeeSeek, DeepSeek 등 모델을 계속 바꿔 (디스크 니머리)
- 유통은 내가 계속 가져가려는 형태로 디스크 기반 AI 검색 베타 테스트

**코엔(Cohere)의 전략:**
- 공짜니까 오피 모델을 막 퍼트려 가지고 많이 다운로드
- 앱 유저를 확보시키고 투자
- 초기 토큰에 따른 비용을 엄청나게 낮춰 침투 빨리
- 유통 채널 확보

**알리바바(AliBaba), 딥스크(DeepSeek):**
- 작년 초에는 개발자용 API 피크 가격 엄청나게 할인했음
- 딥스크 기반 AI 검색 베타 테스트

**결론:**
- 모델 성능은 이제 웬만하면 다 올라감
- 경쟁의 핵심은 누가 더 똑똑하니 이런 게에 우리 관심 없음
- 안전한 콘텐츠를 보시는 분들도 어느 게 더 나아졌냐는 관심 있으시겠지만, 옛날보다는 덜함
- 이 워크플로우를 강조하게 됐다는 게는 실제로 써보면 우리 개발을 할 때 야 이게 훨씬 더 편하다는 실질적 경험에서 누가 더 쓰는 게 좋냐는 측면에서 오피가 굉장히 좀 위협을 받고 있지 않느냐

### 9. 실무 꿀팁

**에이전트 코딩 사용:**
- 기본적으로 에이전트 플랫폼을 얼마나 잘 쓰는지, 어떻게 좋은 건인지 판단
- 설계 단계에서 얼마나 테스트크 잘 쪼개하기
- 우선 수준에 따라서 병렬적으로 처리할 지 여부 결정
- 파운데이션 모델 성능에 따라서도 움직일 수 있음

**프로젝트 구조:**
- 파일이나 모듈 인터페이스, 링크 같은 것들도 모두 체크
- C 로그, 패키지 메이저를 정확하게 다루는 능력

**워크플로우 활용:**
- 복잡한 작업 파이프라이닝 해주기
- 계획을 잘 세워서 병렬로 처리
- 반복되는 개선 사이클

**실무에서의 경쟁:**
- 디자인은 Stitch + Anti-Gravity 조합
- 개발은 Anti-Gravity
- CI/CD와 로그 테스트 자동화
- 모델 미세 성능보다 전체 프로세스 운용 능력이 더 중요

## 💡 실무 팁

**개발자를 위한 통합 전략:**
1. **디자인:** Stitch에서 AI 디자인 에이전트 사용으로 빠르게 프로토타이핑
2. **코딩:** Anti-Gravity에서 전체 앱 개발 자동화
3. **통합:** MCP를 통해 두 도구 연결
4. **협업:** 같이 팀 단위로 워크플로우

**생산성 극대화:**
- 단순 코딩 반복 자동화
- 병렬 작업 처리
- AI 팀 협업
- CI/CD 자동화

**기업 입장:**
- 디자인: Stitch (개발자에게 친숙한 자유)
- 코딩: Anti-Gravity (안정성, 일관성, 재사성)
- 플랫폼: 이미 가지고 있는 것 활용

**비용 효율:**
- 오피와 같은 효과를 더 낮은 비용으로 구현
- 무료 버전 활용 최대화
- 엔터프라이즈 엔터프라이즈로 전환 고려

---

## 📋 트랜스크립트 복사 방법

**방법 1: 터미널에서 복사 (macOS)**
```bash
pbcopy < youtube-inbox/transcripts/haBy-Rhkl4g.txt
```

**방법 2: 터미널에서 복사 (Linux)**
```bash
xclip -sel clip < youtube-inbox/transcripts/haBy-Rhkl4g.txt
```

**방법 3: 별도 파일로 복사**
파일 위치: `youtube-inbox/transcripts/haBy-Rhkl4g.txt`

---

## 📜 전체 트랜스크립트

<details>
<summary>트랜스크립트 펼쳐서 보기</summary>

```text
[0.0s] Imagine if you could combine Google's
[2.1s] number one design agent, Stitch, with
[4.6s] Google's anti-gravity. A new school
[6.6s] dropped, which means that it is now
[8.1s] possible, and it is a cheat code if you
[10.6s] know how to use it correctly. So, in
[12.2s] this video, I'm going to show you
[13.0s] exactly how to combine Stitch and
[14.7s] anti-gravity so you can create gorgeous
[17.2s] designs faster than anybody else and to
[19.5s] a better quality. And unlike other
[21.0s] videos, I'm actually going to show you
[22.2s] full capabilities and how to host
[24.8s] it. If you don't know who I am, my name
[26.2s] is Jack Roberts. I'm currently in South
[28.2s] Africa, hence the background. I built
[29.8s] and sold my last tech startup with over
[31.7s] 60,000 customers and now I run a 7
[34.0s] figure AI automation business. So, if
[36.1s] you haven't already, grab that coffee
[37.6s] like this one from South Africa and
[39.4s] let's dive straight in. So, Google
[40.6s] Stitch is Google's number one design
[42.6s] agent. In simple terms, it is an
[44.1s] AIdriven UI and UX design assistant that
[46.9s] helps you make beautiful designs in
[48.6s] minutes. You can build beautiful
[50.3s] websites, stylish apps, you have
[52.2s] something called 3x mode that let you
[53.7s] build things three times at the exact
[55.7s] same time. And it's also completely free
[58.1s] to use. Some say also as well is powered
[60.1s] by Gemini 3 flash which is at the moment
[62.4s] best UIUX model on planet earth. You
[65.3s] can also extract design identities from
[68.0s] images and websites instantaneously as
[70.8s] well as do what we call multi-page
[72.9s] generation and this is one of the
[74.2s] looping skills that's going to blow your
[75.9s] mind this video. And then we have Google
[77.2s] anti-gravity, big boy so to speak.
[79.1s] And this can create amazing software and
[81.3s] it can automate essentially anything
[83.4s] that you can imagine which basically
[84.0s] means that combining them together means
[86.1s] that you can create, modify and iterate
[87.0s] at scale. Add infin item as they say.
[89.6s] And thing that makes it possible is
[91.9s] this selfbuilding loop between
[94.1s] anti-gravity and Google stitch. Now you
[96.1s] can replicate with this any style. You
[98.0s] can build everything page by page and so
[100.6s] much more. And this is all enabled by
[103.2s] one thing that recently changed and it's
[105.1s] this new stitch skill. And I call them
[107.2s] six power skills cuz it's six
[108.8s] different capabilities now with an
[110.2s] anti-gravity that basically lets you
[112.0s] access unlimited project analysis. You
[114.3s] can build react component systems.
[118.0s] Stitch loops which is going to blow
[120.8s] your mind. We can enhance any prompt in
[121.8s] building of these websites in Stitch.
[122.9s] And we can even create video
[126.0s] walkthroughs for stuff we make in
[127.0s] Stitch. So with that in mind, let's
[128.3s] unlock it. Now, great news is
[130.3s] there's only four things we need to do
[132.3s] to leverage capabilities of Stitch
[133.8s] and anti-gravity. But if we don't
[135.8s] understand some of the basics of Stitch,
[137.4s] there's no way we can possibly leverage
[140.7s] all these superpowers, which is why
[141.7s] first thing is building in Stitch. So,
[143.4s] if you're pro Stitch, feel free to skip
[145.4s] this section. I'll put a timestamps down
[147.2s] below to make life easier. But first
[148.9s] thing I want to draw attention to within
[150.5s] Stitch is this. So, you can give it two
[152.1s] components. I'm also going to show you
[154.0s] when you would go anti-gravity first in
[156.2s] this video. Really important to
[158.7s] understand. So you can add either an
[160.5s] image or a website URL. So for example,
[162.6s] why don't we take our beautiful speech
[164.1s] tech startup glider just released in
[166.2s] beta and let's give this as an example.
[168.2s] So you come over here, you pick your
[169.4s] input sources. You can give multiple and
[171.3s] let's say that we want to look at this
[172.9s] as a competitor URL. I can click on
[173.2s] that. Now any prompt that I give them
[176.2s] will basically lean on this style. So I
[178.3s] might say something like, "Hey there, I
[180.2s] would like you to build for me a
[182.7s] three-page web app for Glider, which is
[185.8s] a speechtoext software. And what I would
[188.5s] like you to do is just make it like a
[190.0s] three-page signup where I don't know you
[191.7s] pick your plan and then maybe you do a

[682 more lines in file. Use offset=101 to continue]