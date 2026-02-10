---
title: Seance 2.0 Full Walkthrough - Bite Dance's New AI Video Model
url: https://www.youtube.com/watch?v=_o2MuUX9UYg
video_id: _o2MuUX9UYg
category: 개발
tags: [개발, 지식, 소재]
date: 2026-02-10
duration_lines: 452
transcript: youtube-inbox/transcripts/_o2MuUX9UYg.txt
---

# Seance 2.0 Full Walkthrough - Bite Dance's New AI Video Model

## 요약

이 영상은 **바이트댄스(Bite Dance)의 Seance 2.0**에 대한 전체 리뷰와 워크쓰루를 제공합니다. 클링 3.0이 SOTA AI 비디오 모델의 새로운 기준으로 선언된 지 1주만에 새로운 경쟁자가 등장했으며, Seance 2.0은 클링에 도전장을 내미는 강력한 모델로 평가됩니다.

## Seance 2.0 개요

### 바이트댄스 프론티어 랩
- 바이트댄스의 프론티어 연구소
- 구글 딥마인드와 유사한 구조
- LLM, 리얼타임, 이미지, 비디오 등 다양한 AI 프로젝트 진행
- 이미지: **Seed Dream**
- 비디오: **Seed Dance** (Seance)

### 이전 버전
- Seed Dance 1.5: 2개월 전 릴리스
- 네이티브 오디오 도입

### 2.0 업데이트
- 클링의 2.6 모델 출시 시점과 거의 동시에 개발
- 클링 3.0과 거의 발맞장에 맞춰 개발
- "jaw-dropping" 수준의 퀄리티

---

## 핵심 기능 및 특징

### 1. 멀티모달 모델

#### 입력 유형 (4가지)
- **이미지**
- **비디오**
- **오디오**
- **텍스트**

#### 레퍼런스 입력 지원
- 최대 **9개 이미지** + **3개 비디오**
- 총 **12개 입력 레퍼런스** 가능
- 풍부한 표현과 더 컨트롤 가능한 생성

### 2. 오디오 지원

#### 입력
- **3초 ~ 15초** 오디오 입력 지원

#### 출력
- **4초 ~ 15초** 선택 가능
- **네이티브 오디오**로 출력

### 3. 이미지-투-비디오 (Image-to-Video)

#### 기본 예시: 8초
- 빨간 드레스를 입은 여자가 흰 셔츠를 말리는 장면
- 전체적으로 매우 고퀄리티

#### 스타일 일관성 예시
- **모나리자** 이미지 + 탄산수 캔
- 모나리자는 2D 평면 유지
- 새로운 요소(목마른 카우보이)가 프레임에 들어옴
- 모델의 추론 능력을 보여줌
- 유리 잡고 있다가 들어올 때 소실 → 테이블 위 유리 잡기
- 완벽하지 않지만 실제적인 에러 포함 (체리피킹 아님)

### 4. 멀티샷 (Multi-Shot)

#### 예시: 여자 걷는 장면
- 스케치 이미지 (19세기 유럽 도시 느낌)
- 프롬프트: "19세기 런던 거리를 걷는 여자"
- 스타일 일관성 유지
- 새로운 요소(자동차, 배경 캐릭터) 도입
- 스타일 변경 없이 프롬프트에 맞는 내용 추가

#### 15초 내 디렉터 모드
- 여러 샷을 한 15초 내에 통합
- 카메라 앵글 시프트 (측면 트래킹 샷)
- 로드사이드 과일 가게(사과, 오렌지) 포함 (초기 입력에 없었던 요소)

### 5. 멀티모달 블렌딩 (Multimodal Blending)

#### 예시: 1인칭 서바이벌 게임
- 4개 이미지 레퍼런스 (1인칭 POV, 금요일 밤 느낌)
- 빨간 비닐봉지 포함
- 다양한 레퍼런스를 블렌딩하여 비디오 생성

### 6. 비디오 인페인팅 (Video Inpainting)

#### 예시: 스토리지 영상 변환
- 남자가 걸어오는 스토리지 영상
- 서브버트 플롯 프롬프트: "스낵 광고로 변환"
- 여자 캐릭터(초기에는 거의 보이지 않음)를 나중에 기억
- 그녀가 앉아 있는 위치 등 모든 것을 기억
- 매우 인상적인 기능

### 7. 타임 트래블링 (Time Traveling)

#### 예시: 비디오의 첫 프레임을 다른 비디오의 마지막 프레임으로
- 부주의한 스피드스케이터(해바라기 꽃잎을 떨어뜨림)
- 스케이트보더가 해바라기 구매 → 스케이트보드 점프
- 생성의 마지막 프레임이 실제로는 초기 비디오의 첫 프레임

### 8. 비디오 인페인팅: 빅토리아 여인

#### 예시: 호수의 빅토리아 여인
- 그녀는 유령이며 당신을 익사시킬 계획
- 프롬프트 1: "여자의 헤어스타일을 긴 빨간 머리로 변경"
- 프롬프트 2: "거대한 흰상어 추가"
- 결과: 고딕 스타일의 빅토리아 조스 영상
- 모델이 프롬프트에 맞춰 스스로 변경
- 수직 프레이밍으로 변경하여 상어가 뒤에 도착하도록 함

---

## 모델 성능 평가

### 장점

#### 1. 물리적 현실감
- 액션 시퀀스의 물리적 현실감 매우 뛰어남
- 좀비가 마치 고기 자루처럼 넘어지는 장면

#### 2. 프롬프트 준수
- 카메라 앵글 시프트, 새로운 요소 추가 등 프롬프트 정확히 이해
- 로드사이드 과일 가게(초기 입력에 없었던 요소) 포함

#### 3. 추론 능력
- 목마른 카우보이가 유리 잡고 있다가 들어올 때 소실 → 테이블 위 유리 잡기
- 모델이 상황을 이해하고 적절한 행동 선택

### 한계점

#### 1. 완벽한 원샷 불가
- 복잡한 액션 시퀀스(격투 등)는 원샷으로 생성 불가
- 여러 생성을 편집해서 연결해야 함

#### 2. 업데이트된 에디터의 제한
- 때때로 술취한 것처럼 작동
- 인상적인 결과를 보여주지 못하는 경우도 있음

#### 3. 현실성 문제
- 너무 완벽한 점프(상자 밟고 점프)는 비현실적으로 느껴질 수 있음
- "wire work" 스타일로 의도된 것일 수 있음

---

## 실제 활용 사례

### 1. 편집을 활용한 액션 시퀀스
- 첸락(Chen Lock)이 보여주는 인상적인 격투 시퀀스
- 원샷이 아닌 여러 생성을 편집해서 연결
- 약간의 노력이 필요하지만 인상적인 결과 가능

### 2. 서브버트 플롯 (Subvert Plot)
- 스토리지 영상의 플롯 뒤집기
- 좋은 사람을 스낵 광고 주인공으로 변환
- 캐릭터가 거의 보이지 않아도 기억하고 나중에 등장시킴

---

## 릴리스 정보

### 현재 상태
- **중국 플랫폼 점민(Jimming)**에서만 사용 가능
- 현재 최적화 중

### 예상 릴리스 스케줄
- **API**: 2월 24일 (비공식 루머)
- **서부 테스트**: 다음 주 초기 (최적화 완료 후)
- **글로벌 롤아웃**: 곧 예상

### 주의사항
- **가짜 플랫폼 경고**:
  - 이미 Seance 2.0 접속을 주장하는 여러 플랫폼 존재
  - 대부분 다른 모델의 비디오 제공
  - 정크 API 호출일 가능성이 높음
  - 곧 종료될 가능성 있음
  - **돈 낭비 주의**

---

## 관련 업데이트

### C Dream (이미지 모델)
- 이미지 모델로 릴리스
- 나노 바나나 E와 유사
- 추후 전체 스위트 접근 시 핸즈온 리뷰 예정

### 텐스론(Tenson)의 후난(Hunan) 업데이트
- 텐스론도 후난 대규모 업데이트 작업 중
- 클링 3.0과 Seance 2.0이 설정한 새로운 기준에 맞춰야 하는 큰 신발 채워야 함

---

## 경쟁 현황

### 새로운 기준 설정
- **Seance 2.0 vs Cling 3.0**
- 두 모델 사이에 새로운 기준이 설정됨

### 향후 전망
- **V4** (클링 4.0)에 대한 기대
- 아직 2월, 더 많은 업데이트 예상
- "wild ride" 예상

---

## 결론

### Seance 2.0의 강점
1. **멀티모달**: 이미지, 비디오, 오디오, 텍스트 입력 지원
2. **다중 레퍼런스**: 최대 12개 입력 레퍼런스
3. **고급 기능**: 멀티샷, 비디오 인페인팅, 서브버트 플롯, 타임 트래블링
4. **물리적 현실감**: 액션 시퀀스의 현실적인 물리
5. **추론 능력**: 상황 이해와 적절한 행동 선택

### 한계점
1. 완벽한 원샷 불가 (복잡한 시퀀스는 편집 필요)
2. 업데이트된 에디터의 제한된 성능
3. 일부 현실성 문제

### 총평
> **"tremendously exciting model"**
>
> 클링 3.0에 강력한 경쟁자로 등장
> 아직 2월, 더 많은 발전 예상

---

## 전체 대본

<details>
<summary>전체 대본 펼치기</summary>

```
So, it's been about a week since I declared Cling 3.0 the new benchmark for state-of-the-art AI video. And well, I mean, it's been a week, and that basically equals about 3 months in AI time. So, yes, we've already got a new challenger to throne. Bite Dance is striking back hard with Seance 2.0. And although Seance 2.0 is not released as of this video. I do have some exclusive info, full walkthrough of all of its features, a likely release frame, and a bunch of examples for us to check out today. With that, get your dancing shoes on. It is time to tango.
Briefly, just to bring us up to speed, seed is Bite Dance's frontier lab. Uh much like Google's deep mind, it focuses on a number of AI projects including LLMs, real time and of course image and video which is you know the thing that we'll be looking at here today. Image and video are split into two different products with seed. There is seed dream for images and seed dance for video and I I constantly get the two of them screwed up. Now's previous version of seed dance which was 1.5 was released uh about 2 months ago and introduced native audio. So with this 2.0 release, bite dance seems to be pacing almost foot for foot with cling who I mean obviously released their 2.6 model around the same time and of course have just released their 3.0 model and just like cling 3.0 it is clear that bite dance has been cooking because well I mean c dance 2.0 looks pretty jaw-dropping. So I reached out to my contact at bite dance to get some internal documents to see exactly what 2.0 0 is capable of, what its feature set is, and well, I mean, buckle up because this one is packed. So, at baseline, Cance 2.0 is multimodal and does have an omni model and supports four types of inputs: image, video, audio, and text. And well, of course, as they say, uh, with richer expression and more controllable generation. I mean, they every every one of them always says that. In this case, it's actually kind of true. And here's kind of crazy part. It can support up to nine images and three videos per input reference. So for a total of like 12 input references. Additionally, as mentioned, it does support audio input at a range of 3 seconds up to 15 seconds and outputs at a selectable range of 4 seconds up to 15 seconds and does do so with native audio. So kicking off on very basic level with one of their examples, uh here is image to video 8 seconds.
So yeah, a woman in a red dress drying some white shirts for in my head cannon, a man in a blue business suit. I mean, overall, nothing, you know, completely mind-blowing here. It looks very good. We're going to start ramping things up as we go along. Staying with image to video, but adding in a new wrinkle, we of course have an image here of Mona Lisa and uh, you know, a glass of soda in a can. So running this
>> overall, I do have to say, you know, pretty decent example here. I do like fact that Mona Lisa kind of, you know, keeps with a 2D plane, at least within her face. Uh, and then, of course, we get a new and novel element with our thirsty cowboy entering frame. Now, I actually have to give Bite Dance some props here for showcasing this particular output, considering that there is a little bit of AI wonk in it. Uh, in that as our cowboy enters frame, if you notice, he's actually holding a glass. And then, of course, as he reaches across, the glass decoheres and then he ends up grabbing the glass that's on the table. I think that's a little bit showcasing how the model act, you know, works essentially that there is kind of a a reasoning model that's in there somewhere. It's like our guy is holding a glass. as it just gets a little tripped up as he enters frame. Now, there are ways to fix that that we'll be taking a look at later on. I just wanted to kind of point that out that uh I appreciate fact that we're not, you know, cherry-picking best of the best. I think that sets unrealistic expectations. Next up, an example on holding stylistic consistency. We have this, you know, sketch image of this woman walking in front of I mean to me it reads as some kind of European city. So running this as a first frame image to video along with a prompt of a woman walking down a 19th century London street, we end up with this showcasing not only is the model able to uh you know stylistically hold on to that initial aesthetic, but also introduce new and novel things like cars and background characters appropriate to that prompt without again changing style. So, bringing a few of those things together and introducing our multi-shot, which of course allows for like kind of a director mode within those 15 seconds, um, we end up with this, which, uh, this looks particularly impressive.
I I got to say, this one is pretty insane. I love this speed ramp here. I think this looks so good. Um, now there is like one little hiccup in here you might have caught. We'll talk about that in a little bit. But in terms of prompt adherence, it not only catches the angle shift to a side tracking shot, but it also catches the roadside fruit stall with apples and oranges, which uh, as a reminder was not in the initial input image. So again, those were examples in kind of more traditional workflow method of an image reference and a text prompt. Um, again, impressively so, don't get me wrong. But where things get really exciting is with the multimodal aspects. Kind of the omnimodel thing of blending together multiple references.
Take for example these four images. Kind of a first person POV survival game kind of vibe. Uh, or just a Friday night that got super out of control. Uh, side note, what's up with this red plastic bag? Uh,
... [대본 계속] ...
```

</details>
