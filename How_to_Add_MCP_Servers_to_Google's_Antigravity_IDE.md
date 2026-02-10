---
title: How to Add MCP Servers to Google's Antigravity IDE
url: https://www.youtube.com/watch?v=TwRPGmBKIY0
video_id: TwRPGmBKIY0
category: 디자인
tags: [디자인, 개발, 강의, 소재, 자료]
date: 2026-02-07
duration_lines: 361
transcript: youtube-inbox/transcripts/TwRPGmBKIY0.txt
---

## 요약

이 영상은 구글의 안티그래비티 IDE에 MCP 서버를 추가하는 방법을 다룹니다.

### 주요 내용
- MCP(Model Context Protocol) 소개
- 안티그래비티 IDE에 MCP 서버 추가 방법
- 설정 및 연동 과정
- 실제 사용 예시

### 핵심 포인트
- MCP 서버를 통한 기능 확장
- 안티그래비티 IDE의 통합 방법
- 개발자 생산성 향상
- 실무 적용 가능

### 관련 키워드
Antigravity, MCP, Model Context Protocol, 구글 IDE, AI 개발, 통합

---

## 영상 정보

- **카테고리:** 개발
- **사용 태그:** 개발, 강의, 자료
- **트랜스크립트 길이:** 361 라인

---

## 📋 트랜스크립트 복사 방법

**방법 1: 터미널에서 복사 (macOS)**
```bash
pbcopy < youtube-inbox/transcripts/TwRPGmBKIY0.txt
```

**방법 2: 터미널에서 복사 (Linux)**
```bash
xclip -sel clip < youtube-inbox/transcripts/TwRPGmBKIY0.txt
```

**방법 3: 별도 파일로 복사**
파일 위치: `youtube-inbox/transcripts/TwRPGmBKIY0.txt`

---

## 📜 전체 트랜스크립트

<details>
<summary>트랜스크립트 펼쳐서 보기</summary>

```text
[0.1s] Recently, Google announced the Gemini 3
[2.1s] Pro and alongside it, their new agentic
[4.6s] development platform called
[6.1s] anti-gravity. Google says this tool is
[8.7s] designed to help you operate at a
[10.6s] higher, more task oriented level. One of
[12.7s] the ways these types of tools enable you
[14.5s] to do that is by making it possible to
[16.6s] install MCP servers within them. In this
[18.7s] video, I'm going to show you how to add
[20.0s] MCP servers to Google's anti-gravity.
[22.3s] Let's get right to it.
[32.2s] All right. After installing anti-gravity
[33.8s] on your operating system, you're
[35.4s] presented with this setup guide. So, I'm
[37.0s] going to click next. I want to start
[39.4s] fresh, but if you are using VS Code or
[41.9s] Windsurf or Cursor, you can import some
[43.8s] of your settings from there, which is
[45.0s] nice, but I want to start from a clean
[46.4s] slate. Going to click next on that.
[48.4s] Personally, I like dark mode, so I chose
[50.3s] that. And then, how do you want to use
[52.2s] the anti-gravity agent? You have secure
[54.9s] mode, review driven development,
[56.6s] agent-driven development, and custom
[59.4s] configuration. They recommend review
[61.3s] driven development, which allows you to
[63.0s] have terminal execution policy, request
[65.4s] review on that review policies, request
[67.6s] review, and the same thing for
[68.6s] JavaScript execution policy. So you can
[71.4s] change this to be always proceed or
[74.2s] basically what this is doing is it's
[75.7s] giving you control over how loose or
[78.8s] strict you want to give permissions to
[81.7s] anti-gravity's agent capabilities. So if
[83.9s] I click on secure secure mode provides
[86.2s] the highest guarantees against possible
[87.6s] vulnerabilities introduced by agentic
[89.4s] tools. It forces terminal browser and
[91.2s] artifact execution policies to require
[92.9s] your confirmation and provides
[94.3s] additional safeguards at the cost of
[95.8s] agent autonomy and iteration speed. This
[98.2s] can be toggled anytime in the settings
[99.8s] page. So personally, I'm going to go
[101.7s] this route and I recommend you do as
[103.6s] well because there's just too many
[105.8s] things happening from a security
[107.0s] perspective in this space that are
[109.0s] leaving you susceptible and vulnerable
[110.7s] to all types of attacks related to this.
[113.2s] So better to er on the side of caution
[115.0s] by using this secure mode than having
[118.1s] full capabilities, especially if it's
[120.4s] your personal machine or a work machine.
[122.9s] You don't want to enable this stuff.
[124.3s] Really quick note on this. Personally, I
[126.2s] like to use cloud development
[127.3s] environments to isolate the context and
[130.4s] environment that the agent has access
[132.5s] to. And then in those types of
[134.2s] situations, I'll give it full access and
[136.2s] allow permissions to just run wild how
[138.7s] it wants. But if I'm running any of
[140.3s] these types of tools on my own local
[142.4s] machine, whether it be a personal or a
[143.8s] work machine, I make sure that it is
[146.4s] restricted to me enabling or giving it
[149.3s] permission each piece by piece as it's
[151.4s] stepping through its tasks that it wants
[152.9s] to do. All right. So, I'm clicking next
[154.2s] on this. Key bindings, we're going to
[156.0s] keep normal, unless you're a Vim user.
[157.8s] Props to you if you can do that. Uh,
[159.9s] extensions, install popular. No, I'm not
[162.4s] going to install. No, no, no. Uncheck.
[165.0s] Uncheck. Uncheck. This is yet another
[167.0s] area, right? I was talking about leaving
[168.9s] yourself susceptible to all kinds of
[171.9s] security issues when it comes to using
[173.4s] AI tools. The same thing applies when it
[175.8s] comes to extensions for your idees, your
[178.8s] browsers you might be using. the more
[181.0s] you are leveraging in that space, more
[183.0s] extensions you have installed, the
[184.6s] greater the risk you're putting on
[186.3s] yourself and your machine. So, try to
[188.6s] keep those things to a minimum, folks.
[190.2s] This is the one thing that's a little
[191.4s] bit of like, do I really need to sign in
[193.4s] with my Google account? Apparently, you
[195.2s] do. There's no way around it. You have
[197.0s] to click on sign in with Google in order
[199.0s] to access anti-gravity. So, I'm going to
[201.0s] step through that really quick and we'll
[202.3s] cut back in once I'm done. All right.
[203.8s] Then you got to accept and sign your
[205.7s] life away to the terms of use as with
[208.0s] any software you install on your
[209.5s] machine. Actually, can I click next if I
[212.2s] don't have to agree? Let's see what
[213.4s] happens. Oh, look at that. I didn't
[215.3s] agree and it let me keep going. Sweet.
[217.3s] All right. At first glance, it's very
[219.5s] similar to Visual Studio Code because
[221.4s] this is a clone of Visual Studio Code
[223.6s] like many of the other IDEs that have
[225.4s] been announced and released these days
[227.3s] where you're going to find things for
[229.4s] MCP servers. It's kind of in a slightly
[232.2s] hidden space in order to find it. But
[234.0s] within the agent view, which is this
[236.2s] right- hand side area, uh I already have
[238.7s] my repo open here, which is why it's
[240.3s] called that. We have the options for
[242.2s] conversing with the model in a planning
[244.6s] mode or a fast mode, which models we
[246.4s] want to use, all that stuff. Where the
[247.9s] MCP server options come into play is
[250.0s] this three little dot menu in the top
[251.7s] right hand corner. Click on that and MCP
[254.4s] servers. And there you have the MCP
[257.4s] store as they put it with a limited list
[260.4s] of MCP servers that they are providing
[262.8s] via this store. So I'm going to show you
[264.6s] how to install one via this mechanism
[267.0s] and then talk about a couple of other
[268.6s] options that you have available to you.
[270.3s] So first off, let's go with one from the
[271.8s] store. I'm going to go with linear.
[273.4s] Linear is a tool for planning and
[275.0s] building products. So essentially
[276.0s] keeping track of your to-do list and
[277.8s] things feature sets that you want to add
[279.3s] to it, you can use linear to help you
[281.0s] out with that. So assuming you want to
[282.9s] use that and have it integrated into
[284.6s] your AI model so that you can keep track
[286.3s] of your to-do list and give those tests
[288.1s] to your agent, Linear can be a great
[289.8s] solution for that. So you click on that
[291.8s] option in the MCP store and then you'll
[293.9s] see this new tab open up with the option
[296.6s] to install. So we click on that, give it
[299.3s] a moment to get all set up. Uh and then
[301.4s] it popped up a tab in my browser
[303.9s] offscreen that I'm not recording right
[305.4s] here to log into my linear account and
[307.0s] authorize this MCP server access to my
[309.4s] linear account. I went and did that and
[311.0s] then we could see this became enabled
[313.1s] now and I have the option to disable it
[314.8s] or uninstall it from this view right up
[317.0s] here. In addition to that, I should be
[319.4s] able to manage now if you scroll to the
[321.0s] top of the MCP store. Again, to get
[322.6s] there is clicking on this three dot menu
[324.6s] and going to MCP servers and then manage
[326.7s] MCP servers, which then brings us to the
[329.3s] manage MCPS tab and capabilities within
[332.1s] anti-gravity. So we can see we have
[333.8s] linear is the only one enabled or
[336.0s] installed right now and all of these
[337.6s] tools that came with it that I can now
[340.2s] leverage as part of working on my code
[342.6s] for my project within linear. All right,
[345.0s] so that's one way but albeit it's very
[347.4s] limited to the number of MCP servers and
[349.4s] you might have other MCP servers not
[351.1s] listed in the store that you want to
[352.8s] use. So let's explore how you can get
[355.2s] those set up and installed as well. All
[356.9s] right, so if you want to add a custom
[358.1s] MCP server, the way you do that is from
[360.3s] the manage MCPS view. Again, you can get
[363.0s] to that from this manage MCP servers
[364.7s] link here. Once you're in there, you
[366.6s] want to click on view raw config. This
[369.2s] then shows you the JSON file for the
[371.4s] MCP_config JSON that defines all your
[374.1s] MCP servers to Google's anti-gravity.
[377.4s] So, what I'm going to do is I'm going to
[378.6s] paste in the MCP server that I want to
[381.0s] add. In this case, it's the Postman MCP
[383.4s] server, which if you're not familiar,
[384.6s] Postman, among other things, can help
[386.7s] you with testing out your REST API by
[389.4s] making REST based requests to your API
[391.8s] for you, that type of thing. And so
[393.0s] maybe you want your agent to be able to
[395.5s] test the API endpoints that it builds
[397.3s] out for you. You can leverage something
[398.6s] like Postman for that among other
[400.5s] things. So in that case, this is how we
[402.4s] set it up. We're using MPX. Again, we're
[404.2s] going to use this package, the Postman
[406.2s] MCP server. And then if you have an API
[408.2s] key for it, you can enter that in here
[410.3s] as well. If you use Postman and you want
[412.5s] to get your API key, you're going to
[413.8s] want to go to this URL here,
[415.4s] web.postman.co/settings/me/appi
[419.4s] keys. And that's where you can create an
[421.0s] API key and then add it to the MCP
[422.9s] server if you'd like for your use case.
[424.7s] All right, that all set up as it is. I
[427.0s] save this. I come back over here to the
[429.1s] manage MCPS view and I click on refresh.
[431.5s] We should see after a few seconds that
[433.4s] new MCP server and the tools associated
[435.7s] with that available here. And there we
[437.6s] go. We have Postman added with 40 tools
[440.4s] enabled for it. With that, we get a
[442.4s] warning now from anti-gravity that if we
[444.6s] want to optimize agent, the capability
[446.7s] within anti-gravity. They recommend only
[449.4s] enabling 50 tools. So, at this point, we
[451.7s] have 63 out of 100 right now total
[454.5s] available to us. So, that's something to
[455.8s] keep in mind when managing your MCP
[457.7s] servers and the use cases you may have
[459.1s] for those MCP servers. you might want to
[460.8s] toggle on or off ones that you don't
[462.6s] actually need to help save some of that
[464.6s] space. Now, those two approaches out of
[466.5s] the way on adding MCP service
[467.9s] anti-gravity, there is a third one
[470.1s] available to you, and that's via
[471.7s] extensions. These extensions take
[473.4s] advantage of the capability to enable
[475.0s] MCP servers alongside the normal
[477.4s] functionality that you would have from
[478.8s] an extension within these IDEs. So, let
[481.2s] me show you how to do that. I want to
[482.7s] add the Sneak Studio MCP server to
[485.3s] enable me to do security scanning
[486.9s] against my projects. And I'm going to do
[488.2s] that by installing the sneak extension
[490.0s] in anti-gravity here. So for that, we're
[491.9s] going to head on over to the extensions
[493.4s] view, which is this little icon here.
[495.3s] And you're going to search for sneak
[496.8s] security. And in there, we'll find the
[499.0s] right one, which is this one here. I'm
[500.6s] going to click on install. Going to say
[502.6s] I trust this publisher and install. And
[504.8s] let it go ahead and do its thing. And
[506.0s] we'll come back once that's set up and
[507.7s] ready to go. So after the Sneak
[509.3s] extension gets installed in
[510.5s] anti-gravity, you will likely get
[512.3s] prompted with this message. Do you want
[514.7s] to enable sneak to automatically scan
[516.3s] and secure AI generated code? Consider
[518.6s] enabling this if you're using an AI
[520.4s] agent in your IDE, which we will be. So,
[522.6s] I'm going to say yes to this. Once you
[524.7s] have that, you head on over to the sneak
[526.4s] extension view that you see here. You're
[528.6s] going to want to say connect and trust,
[530.1s] which will open up a tab in your
[531.4s] browser. You'll sign into your sneak
[533.0s] account or sign up for a free account if
[534.8s] you'd like. And then it'll bring you
[536.1s] back over to anti-gravity. Then, once
[538.4s] I'm signed in, we'll see that this view,
[540.6s] the extension view, changes. If we go
[542.3s] back over to the manage MCP's page and
[544.9s] you click refresh, you'll notice the new
[547.5s] Sneak MCP server is here along with all
[549.8s] the tools that come baked in with that.
[551.6s] Sneak AI bomb, sneak code scan, and a
[554.7s] bunch of other options that you have
[556.0s] here to help enable you to make sure
[557.7s] things are secure at Inception when
[559.7s] using AI coding tools. All right. So now
[561.5s] I'm going to test out having the agent
[563.2s] leverage one of my MCP servers. In this
[565.3s] case, the Sneak Studio MCP server to
[567.7s] check the security of my open source
[569.5s] dependencies in let's say the cursor
[571.4s] small directory of this project. All
[573.0s] right. So I'm going to send that off to
[575.1s] let's use the fast mode for this. I'm
[577.2s] going to send it off to Gemini 3 Pro in
[579.2s] this agent mode. So right off the bat,
[581.4s] it noticed that checking dependencies it
[583.1s] needs to use the sky scan. And then in
[585.4s] doing that, it checked out some more
[587.4s] things like the file structure. And now
[589.8s] I can see it's running the sneak trust
[591.6s] command which prompted me on my browser
[594.4s] on the lefth hand side to trust this
[596.4s] folder path in particular the cursor
[598.7s] small folder path on my machine. So I'm
[600.6s] going to click trust path on my other
[602.5s] monitor here and it says success. You
[604.6s] can now close this page and now the
[606.6s] agent continued on with its process here
[609.3s] and we'll keep track of what's happening
[610.9s] what it's doing there as things
[612.5s] progress. Okay, so looks like it did
[614.9s] analyze the package JSON and use sneak
[617.8s] to scan for things, but it's taking a
[619.8s] step further and trying to update to the
[623.2s] latest and greatest of these packages
[625.0s] that likely have vulnerabilities in them
[627.1s] that were reported by Sneak. In fact,
[629.2s] let's see. So, we can see the output
[630.9s] from the Sneak Sky scan software
[633.0s] composition analysis scan that was
[634.6s] happening there. And it found a couple
[636.7s] of things. your dependencies are out of
[638.8s] date otherwise you would be using newer
[641.0s] version of that remediation upgrade to
[643.7s] express at 4.21.1.
[646.3s] So there you go. There's just a quick
[647.8s] example of that showing how that's
[649.9s] working and the agent going a little bit
[652.0s] further than what I asked it to do. I
[653.7s] really just wanted it to let me know
[655.2s] about the vulnerabilities. But in this
[657.0s] case it's trying to mitigate the risk
[659.0s] with those vulnerabilities by upgrading
[660.9s] to the packages that have patches in
[662.4s] them which is fantastic to have. There's
[664.2s] another reason why you would want to
[665.6s] leverage MCP servers and in particular
[667.4s] the sneak studio MCP server so you can
[669.3s] make sure that the choices the AI is
[671.0s] making for you in the process or task
[673.5s] that you're asking it and prompting it
[674.9s] to do is taking into consideration the
[677.5s] security implications of those decisions
[679.4s] as it goes on. So there you have it.
[681.0s] That's three different ways of adding
[682.3s] MCP servers to Google's anti-gravity
[684.6s] IDE. And just to recap, you have the MCP
[686.9s] store which a albeit limited list of MCP
[689.4s] servers at the time of this recording
[690.6s] and that may expand over time I assume.
[692.8s] You have the custom JSON configuration
[694.7s] settings that you can manually add MCP
[696.7s] servers to from there. And then you have
[698.5s] the third way, which is via extensions
[700.8s] that come with an MCP server bundled
[702.8s] into them, like the one I showed you
[704.2s] from Sneak Studio. So, now that you know
[706.2s] how to add MCP servers, I'm curious what
[708.2s] MCP servers you are looking to leverage
[710.0s] with inside of Google's anti-gravity.
[712.0s] Let me know in the comments below. That
[713.6s] does it for this video. If you got value
[714.9s] out of it, be sure to like it down below
[716.2s] and share with somebody who could put it
[717.4s] to use. And if you made it this far,
[719.4s] subscribe to the channel so you don't
[720.9s] miss out on upcoming videos. Thanks for
[722.9s] watching and happy safe coding everyone.
```

</details>
