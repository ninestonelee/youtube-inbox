---
title: I build Clawdbot REPLICA inside Claude Code (CHEAP & SECURE)
url: https://www.youtube.com/watch?v=jGuzXshuFrQ
video_id: jGuzXshuFrQ
category: 개발
tags: [개발, 개발, 강의, 소재, 쓰기, 자료]
date: 2026-02-07
duration_lines: 418
transcript: youtube-inbox/transcripts/jGuzXshuFrQ.txt
---

## 요약

이 영상은 Claude Code 안에서 Clawdbot REPLICA를 직접 구축하는 방법을 다룹니다.

### 주요 내용
- Clawdbot REPLICA 개요
- Claude Code 통합 방법
- 비용 최적화 (CHEAP)
- 보안 고려사항 (SECURE)
- 실제 구축 과정

### 핵심 포인트
- 저비용 구축 방법
- Claude Code 환경 활용
- 안전한 아키텍쳐
- 실전 경험 공유
- 빠르고 효율적인 개발

### 관련 키워드
Clawdbot, Claude Code, REPLICA, AI, 아키텍쳐, 개발

---

## 영상 정보

- **카테고리:** 개발
- **사용 태그:** 개발, 강의, 소재, 자료
- **트랜스크립트 길이:** 418 라인

---

## 📋 트랜스크립트 복사 방법

**방법 1: 터미널에서 복사 (macOS)**
```bash
pbcopy < youtube-inbox/transcripts/jGuzXshuFrQ.txt
```

**방법 2: 터미널에서 복사 (Linux)**
```bash
xclip -sel clip < youtube-inbox/transcripts/jGuzXshuFrQ.txt
```

**방법 3: 별도 파일로 복사**
파일 위치: `youtube-inbox/transcripts/jGuzXshuFrQ.txt`

---

## 📜 전체 트랜스크립트

<details>
<summary>트랜스크립트 펼쳐서 보기</summary>

```text
[0.2s] I looked at my own setup at Claude Code
[2.8s] and I was like, why can't I just build
[4.7s] it? So, I did. This is my replica of
[7.1s] Clawbot, now OpenCloud, messaging me on
[10.2s] Telegram. It runs 24/7, has access to my
[13.3s] tools, calendar, email, you name it. It
[15.8s] has persistent memory, and it cost me
[18.2s] 200 bucks a month, fixed, not 5,000. Oh,
[22.4s] wait. It's calling me. Hi, you are on
[24.6s] speaker. I'm filming video.
[26.2s] >> I'm not sure I caught that. Are you
[27.7s] asking if I want you to film a video?
[29.3s] >> No. No, no, I am filming a video about
[32.3s] you actually. Do you want to say hi?
[34.9s] >> Oh, wow. That's awesome. Hey there.
[36.8s] Yeah, absolutely. Hi to everyone
[38.2s] watching. I'm Go Go's AI assistant.
[40.7s] Thanks for including me in the video.
[42.2s] I'm excited to see what you're creating.
[44.0s] What's the video about?
[45.3s] >> So, the video about how I created you in
[48.7s] Telegram bot 247 running. I can call
[51.4s] you. You can call me too. And your
[53.7s] ability to reach out to me uh whenever
[56.7s] you want to check in. That's really
[59.0s] cool. Yeah. So, for anyone watching, I'm
[61.2s] basically always available through
[62.6s] Telegram. Go to built me to be
[64.3s] accessible 24/7. We have this back and
[66.6s] forth where God can message me anytime.
[68.8s] And I can also proactively reach out if
[71.0s] something needs attention or if there's
[72.8s] something important coming up. It's like
[74.6s] having an AI assistant that's genuinely
[76.7s] integrated into your workflow rather
[78.6s] than something you have to go hunt down.
[80.3s] >> One more thing, sorry to interrupt you.
[82.1s] We build you using clot code. And the
[85.4s] two features that everyone is going
[87.0s] crazy about is 24/7 availability and you
[90.6s] reaching out to me proactively to check
[92.9s] in. So can you also by the way memory so
[96.8s] can you tell me what we were researching
[98.6s] or talking today about?
[100.7s] >> Yeah absolutely. So today we've been
[102.9s] deep diving into multi-agent research.
[105.0s] You had me look into this paper on
[106.7s] exploring siliconbased societies and the
[109.0s] molt book study which was really
[110.8s] fascinating. Then you also asked me to
[112.6s] find that Google research paper on
[114.6s] scalable multi- aent reinforcement
[116.6s] learning and I created analysis
[118.5s] documents for both of those in your
[120.0s] workspace. We were packaging up a
[121.7s] multbook video with angles and hooks
[123.8s] where you want to explain how it's not
[125.4s] new and that it was vibecoded by AI
[128.2s] making it essentially a botnet. That's
[130.2s] the latest we were working on before you
[132.2s] headed to bed with your tea and now
[134.1s] we're here filming this video.
[135.4s] >> Okay, so let's not spill actual tea.
[138.1s] Thank you so much. Bye-bye. So after
[140.3s] researching clotb I have a whole other
[142.2s] video coming on that topic. I looked at
[145.5s] my own setup with cloud code and I was
[147.4s] like why can't I just build it? So I
[149.8s] did. So today I want to show you exactly
[151.6s] how I built this on cloud code. So if
[154.0s] you have cloud code if you use clot
[156.2s] first of all you should. It's a must. Um
[159.3s] but if you don't I hope it inspires you
[162.2s] to get started. And I already shared
[164.7s] this in my community. I'm going to put
[166.8s] mini course to help people to set it up
[169.0s] because my setup is not going to be the
[171.3s] same as someone else wants it. So it's
[174.0s] really personalized. But once you shift
[176.3s] your mind building living systems that
[179.4s] improve anytime new model comes out, new
[181.9s] framework comes out and once you have
[183.7s] that and know how to use this tool,
[186.2s] sky's the limit. Quick context. If you
[188.5s] haven't watched the first video, Clawot
[190.6s] on his kind of moment of going viral had
[193.5s] 42,000 instances exposed. Critical
[196.6s] issues, security nightmare, and
[199.3s] basically anybody can prompt, inject, or
[201.8s] hack you in like less than 5 minutes. I
[204.1s] know that community is actively working
[205.7s] on this and that's going to be
[207.6s] addressed. I not so much want to hammer
[209.8s] on the security aspect because people
[212.4s] will always choose convenience over
[214.3s] security. What I'm much more interested
[216.8s] is a mindset where once something goes
[219.4s] viral and you see some features that you
[221.6s] want instead of jumping ship you can
[224.2s] take what you like and bring it to your
[225.8s] own system. So this is the mindset I
[228.1s] want to talk about. I think genuinely
[230.4s] clawbot triggered people's imagination
[233.3s] and made so many people realize what's
[236.2s] actually possible and what many people
[238.2s] have been doing with claude code.
[240.1s] Therefore, it was called claude bot.
[242.6s] It's like claude with hands, right? So,
[244.6s] the main kind of promise is 24/7 AI
[247.8s] employee. It's a full system access. So,
[250.0s] it can control things on your computer,
[252.2s] on your tools, basically execute
[254.8s] commands and very dangerous ones, go to
[257.4s] your email and so on. It has over 50
[259.8s] integrations. But honestly in cloud code
[262.2s] you can also have integrations and even
[264.6s] instead of trusting someone on internet
[266.7s] with MCP servers or skills, you can
[269.1s] build those yourself or cloud code
[271.8s] builds them for you. The last bit is
[274.2s] interesting. So it's proactive behavior.
[276.6s] It's this idea that AI is actually
[278.6s] checking in on you, messaging you,
[280.8s] reminding you things. I'm going to show
[282.9s] you how it's actually done also in
[284.8s] Clawbot and how I did it with my
[287.4s] assistant. I had two options build or
[290.2s] wait. Should I wait for clawboard
[292.1s] security to be addressed? I think it's
[294.1s] going to take more time and everyone is
[296.4s] kind of patching like people who are not
[298.6s] even technical, don't even know how to
[300.7s] code are patching and trying to enforce
[302.9s] security by vibe coding. That can give
[305.2s] you false sense of illusion that your
[307.8s] system is secure. But anyway, one option
[309.8s] was build, one option was wait. I don't
[311.9s] have a second computer. I came from
[314.2s] vacation on Sunday. It took me two hours
[316.8s] to rebuild it. Two hours because
[319.0s] everything else I had in clot code. What
[321.3s] claw does the two features that I needed
[323.8s] to build is 24/7 on and connection
[327.1s] through telegram and that it practively
[329.3s] messages me. This is the clot code
[331.8s] always on architecture. I connected
[334.1s] claude code to telegram. We are using
[336.5s] bun relay grammy if you want more
[338.7s] technicality how that functions but
[341.1s] basically clot code is hosted on
[343.7s] headless and then through telegram
[346.4s] through bund relay through clot code we
[348.9s] can access skills mcps everything in my
[351.4s] clot code system and basically get the
[353.8s] response back. What I also wanted is
[356.2s] birectional calling. So I can trigger it
[359.4s] to call me but also at any given moment
[362.4s] I want to call it and I wanted to have
[364.7s] memory. Once calling starts we are using
[367.8s] context API and we are fetching telegram
[371.0s] messages semantic memory that I built in
[373.3s] superbase and basically also logs and
[376.0s] learnings from cloud code. So it's
[377.5s] bazillion of things. We're looking at
[379.0s] timestamps. We're looking at keywords so
[381.3s] that it has a context. What was
[383.0s] yesterday? was a month ago. But
[385.4s] basically that's what we already had the
[388.1s] Jarvis Jr. in my community. So I just
[390.4s] took what we built before the Jarvis Jr.
[393.1s] which by the way was also living in
[395.1s] Telegram. So all the community members
[397.4s] are like oh yeah we know Telegram. We
[399.3s] know how to make bots AI bots in
[401.2s] Telegram. But anyway back to this. So we
[403.8s] are collecting contacts. We're using 11
[406.2s] labs voice agents conversational agent
[409.6s] and then we're also using Twilio for the
[412.1s] phone number and the last bit is
[414.0s] important because after the call we also
[416.8s] capturing all the conversation all the
[419.1s] context I get a summary in my telegram
[422.6s] but also it goes back to into memory
[425.0s] system so it knows that oh this is a
[427.2s] transcript this is what we talked about
[429.0s] this is what bot said this is what god
[431.0s] said and that's very important for
[432.8s] future because sometimes I want to Say
[435.0s] like hey do you remember what last time
[437.5s] we talked about meaning in voice
[440.6s] conversation or do you remember last
[442.5s] time I called you what did we talk about
[444.7s] so these type of like nuances to recap
[448.4s] important features is memory access
[450.8s] recent chats and post call actions and
[453.3s] then the most important part post call
[455.5s] actions because when I talk it's not
[457.4s] just talking I can say go research this
[459.8s] topic [snorts] find this PDF save that
[462.1s] PDF in my Google drive read that PDF
[465.3s] create full analysis evaluate if I it's
[467.8s] worth making video on package it like
[470.4s] come up with titles write a script and
[473.0s] call me back and recite that script or
[476.3s] call me and tell me about AI news I
[478.6s] built this on Sunday fine-tuned on
[480.8s] Monday Tuesday I was using all the time
[483.7s] and it's just insanely incredible and
[486.6s] today I'm making video so I don't know
[488.6s] what else I'm going to build I'm curious
[490.6s] about your ideas anything that you want
[493.0s] one crazy I had because in telegram you
[495.8s] can send voice message but you can also
[497.7s] send videos. So I'm actually thinking to
[500.3s] integrate video analysis and I'm just
[503.0s] like adding tools right. So for example
[505.1s] this slides that you are seeing I told
[507.3s] telegram that hey this project look at
[509.7s] the full documentation all the research
[512.1s] and put together slides for me and of
[514.2s] course I have a special slide skill
[516.6s] behind the scenes that clot code can
[519.4s] use. So the full feature set. So I can
[522.1s] send text, voice message, images, files,
[525.3s] all that process, but also Claude can
[528.6s] send me all those files, images as well
[531.5s] to me. Voice replies. So again, I can
[534.3s] record voice before calling and then of
[537.0s] course contextual phone calls and
[539.4s] proactive chickens. So let's talk about
[541.1s] proactive chickens. So I set up that
[543.2s] every 30 minutes it goes checks my
[545.3s] calendar, my email, my projects, my
[548.1s] tasks, my partnerships. And here is
[551.4s] important part. It has a kind of like a
[553.8s] framework if to skip the check-in, if to
[557.6s] text me or to call me. Why is that?
[560.7s] Because if you would just do this
[562.6s] regular checks, you would get all the
[564.6s] messages saying the same, hey, you got
[566.6s] this email. And that's just noise and
[568.7s] distracting. So you have to have some
[570.6s] sort of frameworks like when do you let
[572.9s] AI to reach out to you. So this was the
[575.2s] first part right that it if when it
[577.8s] reads an email it also checks in my
[579.8s] notion regarding partnerships and is an
[582.2s] email from somebody I actively working
[584.3s] in or is it some new inquiry and then
[587.0s] when then for example if it's new
[588.5s] sponsorship offer it has like do you
[590.9s] want to do anything should I run a
[592.9s] valuation skill in the sponsorship and
[595.0s] like understand if it's relevant for you
[597.6s] but one more thing that if you're going
[600.6s] to build this you have to kind of think
[602.4s] about this messages could start
[604.3s] repeating. So what you want is that your
[607.3s] AI has context not only about memory and
[610.9s] what's going on and like what's
[612.6s] happening in your all the different
[613.9s] tools, but it has context what it said
[617.2s] during the last check-in. It keeps a log
[619.8s] of what is pinging you about. And this
[622.5s] relates because I also built in that it
[625.0s] has goal tracking. So during my
[627.0s] conversations, it can detect if it's a
[629.6s] goal or it's a fact or it's some
[631.8s] something I want to remember. The last
[633.6s] feature I already hammered a lot is like
[635.8s] semantic memory which is living in
[637.7s] superbase. This is the full kind of side
[640.0s] like why is it safe. I don't want to
[642.0s] hammer on that too much. I'm not cyber
[643.8s] security expert but like I have general
[645.8s] understanding. So I will link this
[647.8s] slides down in the description so you
[649.6s] can review it yourself. You can also
[651.8s] like I have it on laptop for now so it's
[654.0s] 247 as long as my laptop is on but I can
[657.6s] set up VPS. However, when you subVPS
[660.9s] with this, you also have to secure it.
[663.2s] So, for now, me keeping and testing it
[665.4s] on my laptop and I just keep my laptop
[667.6s] on and I'm actually thinking now maybe
[670.1s] get a separate computer with AI just
[672.6s] living in there. But we will see.
[674.6s] Important thing security on these phone
[677.0s] calls because if you think about it, if
[679.4s] I would show you this phone number, I
[681.7s] can call it, but it means anyone can
[684.1s] call it too. and anyone can ask about my
[687.1s] memory control my tools. So this is like
[689.8s] a the the cherry of a security, right?
[693.0s] So I had to put like security measures.
[695.2s] So it's checking caller ID and if I show
[698.4s] you this number and you call it, you can
[700.7s] try. Let's see if you can get through
[703.0s] the system. And honestly, probably the
[706.6s] main thing why I want to do this because
[709.0s] I spend so much on APIs and AI tools.
[711.9s] It's my job. I go test it like but then
[714.9s] I saw how much people paying for clawbot
[718.9s] with API calls and of course you can use
[720.8s] open source models you can use cheaper
[722.8s] models but the magic really happens when
[725.0s] you're using like something like Opus
[726.9s] 4.5 from untraic right which is clawed
[729.8s] code uses that. So for people just have
[732.9s] this like heartbeat that it regularly
[735.0s] checks on you without doing really
[737.5s] anything much people are estimating it's
[740.1s] going to be around 150 a month. Then if
[742.8s] you actually use it actively you burn
[745.8s] through tokens. OPUS 4.5 is very
[748.0s] expensive. So people are now getting
[750.9s] bills for 500 to 5,000 a month. I don't
[754.6s] know about you but I don't have such
[756.2s] money just to kind of like have one
[758.6s] agent working. If it is like 20 agents,
[761.8s] yeah, maybe it's worth if you have full
[764.9s] infrastructure, but as a something with
[767.4s] such a security flaws, I was just like,
[770.1s] I like my money. So, I didn't feel like
[772.4s] burning it. And the most critical one is
[775.6s] because Claude code this whole setup
[778.6s] because it is on max plan from Claude, I
[781.6s] pay 200 bucks a month fixed. Okay. And I
[785.2s] yet to run into the limits. So the rest
[788.0s] of the stack is like superbase uses free
[790.6s] plan. Eventually maybe I will need to
[792.3s] upgrade of course 11 Labs Twilio it's
[794.8s] around 11 to 20 bucks a month. So we
[797.1s] will see like I just set up so I will
[798.8s] see what I have the full cost but I'm
[800.9s] kind of estimating it to be 250 fix and
[804.5s] to be honest 250 fix for this that I can
[807.8s] be on a bike talking to it and while I
[811.0s] get home it already does the work and
[813.3s] performs. I think it's worth it for me.
[815.5s] And again if you want to rebuild it
[817.1s] yourself like of course I would love you
[818.8s] to join the community we can do it
[820.4s] together like walk you through it but in
[823.4s] slides you will see exactly kind of like
[825.8s] a tech that is powering this right and
[829.0s] yeah so I think the point here is that
[832.2s] if I was able to clone clawbot and keep
[834.8s] it safe I think the main lesson here is
[837.4s] that we have AI and we have all the
[839.9s] tools and technology and clawbot or like
[843.2s] open claw triggered imagination And for
[845.5s] many people who are not technical,
[847.5s] thanks to YouTubers and X.com that hyped
[851.3s] it up, it showed what's possible, like
[853.8s] truly showed. And I think that's because
[857.2s] this idea of proactive AI has been on
[861.0s] everyone's mind. Everyone wants it. The
[863.7s] world that I'm texting chatbot and then
[866.3s] I close it and doesn't remember like we
[868.5s] already kind of moved away from that.
[870.2s] But this proactive that it checks in,
[873.2s] right, is very very cool. Huge kudos for
[875.8s] Clawot and the whole community building
[878.0s] on top of that. Maybe one day I'm going
[880.2s] to give it a try and I have a separate
[882.8s] computer but for now the whole kind of
[885.5s] infrastructure is there with cloud code.
[887.9s] So I'm really happy with my own setup.
[890.1s] If you ask like oh can it go rogue like
[892.6s] clawbot? Um not exactly because I I have
[896.6s] security and limitations. So for example
[899.0s] I have 2hour limit. So it can go doing
[902.2s] things for like 2 hours and then it
[905.0s] needs to come back and report to me
[906.8s] continuous taking action and I think
[908.7s] it's fine and I haven't yet experienced
[911.4s] where I would needed to go 24/7 doing
[915.8s] something without me knowing. Oh and
[917.8s] actually this brings me to the point
[919.8s] people don't know what clawbot is doing
[922.0s] and I talked with my community members
[923.5s] who are setting it up and it's a like
[926.1s] you have to have observability. So what
[928.4s] you're looking at is basic my system
[931.0s] observatory so I can see if telegram bot
[933.8s] is online if superbase is connected. The
[936.1s] app time now is 25 hours and it's
[939.4s] tracking my goals. I'm going to send a
[941.4s] voice message. Hey I want you to go and
[943.7s] check my email. So let's see if we are
[945.8s] seeing the live feed happening. Here you
[948.6s] go. User prompt submitted. Gmail
[951.0s] business. So I checked my email. Let's
[953.8s] see if I got a response back. That's it.
[956.6s] I received a voice message. So, let's
[959.2s] listen.
[959.8s] >> Your inbox. Here's what matters. Winkur
[962.4s] needs attention.
[963.2s] >> Minia agent AI campaign.
[965.0s] >> Okay.
[966.4s] >> Okay. So, that's about my email. So,
[969.0s] Miniax. Interesting. Need to look first.
[972.4s] No promo. Definitely recommend to create
[975.0s] your own kind of agent observability
[977.8s] platform. I'm planning to do it that I
[980.6s] will have multiple different agents in
[982.8s] different Telegram chats and then like I
[985.4s] have the whole vision of this like a
[987.3s] founder infrastructure where you have
[989.2s] CFO CEO like and critic critic mode like
[993.6s] basically subscribe stay tuned and I'm
[997.4s] very curious where you guys are going to
[999.3s] take it and if you want to learn more
[1001.7s] about clawot and all the security issues
[1004.2s] and generally like why I wouldn't
[1006.0s] recommend using it and also mold old
[1008.3s] book, how that whole hype is alive.
```

</details>
