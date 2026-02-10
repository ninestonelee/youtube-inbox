---
title: Master 95% of Agent Zero in 28 mins
url: https://www.youtube.com/watch?v=45-Y8I_Nn4I
video_id: 45-Y8I_Nn4I
category: 개발
tags: [개발, 개발, 지식, 강의, 소재, 쓰기, 자료]
date: 2026-02-07
duration_lines: 812
transcript: youtube-inbox/transcripts/45-Y8I_Nn4I.txt
---

## 요약

이 영상은 28분 만에 Agent Zero의 95%를 마스터하는 방법을 다룹니다.

### 주요 내용
- Agent Zero 소개
- 핵심 기능 및 사용법
- 95% 마스터를 위한 팁과 전략
- 실제 데모 및 적용 방법

### 핵심 포인트
- 빠른 학습 속도 (28분 완성)
- Agent Zero의 핵심 기능
- 실전 활용 가능
- 높은 마스터링 비율

### 관련 키워드
Agent Zero, AI, 마스터링, 빠른 학습, 데모

---

## 영상 정보

- **카테고리:** 개발
- **사용 태그:** 개발, 강의, 자료
- **트랜스크립트 길이:** 812 라인

---

## 📋 트랜스크립트 복사 방법

**방법 1: 터미널에서 복사 (macOS)**
```bash
pbcopy < youtube-inbox/transcripts/45-Y8I_Nn4I.txt
```

**방법 2: 터미널에서 복사 (Linux)**
```bash
xclip -sel clip < youtube-inbox/transcripts/45-Y8I_Nn4I.txt
```

**방법 3: 별도 파일로 복사**
파일 위치: `youtube-inbox/transcripts/45-Y8I_Nn4I.txt`

---

## 📜 전체 트랜스크립트

<details>
<summary>트랜스크립트 펼쳐서 보기</summary>

```text
[0.1s] Agent Zero is the most powerful AI agent
[2.4s] on the market, and putting it on a VPS
[4.6s] makes it even stronger. With Agent Zero,
[6.7s] you can analyze thousands of files
[8.5s] autonomously, edit videos with code, use
[11.0s] the browser like a human would, and get
[13.1s] free inference for AI models. Agent Zero
[15.7s] is the world's first super agent. And
[17.8s] it's also open- source, private, and
[20.1s] free to use. In this video, I'll show
[21.8s] you how to set up Agent Zero on a VPS so
[24.2s] that it's running 24/7. But I do have to
[26.6s] warn you though, Agent Zero is very
[28.7s] powerful. It will do whatever you tell
[30.9s] it to do. So, make sure to use it
[32.6s] ethically. First, we're going to type in
[34.2s] docker- version to see if we have Docker
[37.1s] installed or not. But, as you can see,
[39.0s] we don't have it installed. So, we're
[40.7s] going to install it from scratch. The
[42.4s] first command I'm going to do is a curl
[43.9s] command to install Docker. I'm going to
[45.9s] leave this below the video so you
[47.6s] actually have it too. But, we also need
[49.0s] to do one more command for sudo. Now,
[50.9s] the reason we need a second command is
[53.0s] to run the install script. So, the first
[55.0s] one just downloads it. The second runs
[57.2s] the script. As you can see, it's going
[59.4s] and I think it should be finished. All
[61.4s] right, it's it's done. So now we should
[63.0s] have Docker. We type in clear docker-
[65.8s] version again. Let's see if we have it.
[68.0s] We do have it. Beautiful. Version
[69.4s] 29.2.1. So now type in cd right in the
[72.7s] root directory. And then we need to
[74.5s] create a file. So type in nano
[76.2s] docker-mpose.yamel
[79.8s] yiml. Enter. This will open the nano
[83.0s] editor. Now for this, this is probably
[85.4s] the most confusing part. I created the
[87.8s] GitHub gist. Again, I'm going to leave
[89.2s] this below the video. So, you can just
[90.5s] open this. But all you need to do is you
[92.3s] need to copy the contents of this. So,
[94.1s] just highlight everything. Boom. Ctrl +
[96.9s] C. Go back to the terminal and just
[98.8s] paste it in here. All right. So, when
[100.1s] you paste these contents from the GitHub
[102.0s] gist, you need to change three things,
[103.9s] right? First, the login and the
[105.8s] password. Obviously, don't use admin
[107.7s] admin. Use something more secure than
[109.8s] this. But then, we also need to replace
[111.4s] the open our API key so that we can use
[113.8s] the new released Opus 4.6 six with agent
[116.7s] zero and this model is even better at
[118.4s] tool calling and at using the terminal
[120.3s] which makes it especially good for agent
[122.4s] zero. So of course I'm going to show you
[124.2s] how to use it. It literally released
[125.8s] like 20 minutes ago. So you're getting
[127.4s] super early view of Opus 4.6. So inside
[130.6s] of open router go to top right keys
[132.6s] create API key agent zero bps. Boom. Now
[138.1s] do not share API keys with anybody. I'm
[140.2s] going to delete mine before uploading
[141.6s] the video here. I'm just going to paste
[143.4s] it in. And then we need to do two
[145.0s] commands. Ctrl O to save and you need to
[148.0s] hit enter to confirm the file name and
[150.0s] then Ctrl X to exit the nano editor. And
[153.0s] now we should be able to start agent
[155.0s] zero. So let me do clear again. And the
[158.1s] last remaining command is docker compose
[162.3s] up dash d enter.
[165.8s] So now it's going to pull the agent zero
[167.6s] image from docker.
[169.8s] And this is a couple gigabytes. So it
[171.8s] might take a while depending on how fast
[173.4s] your internet is. And the reason it's a
[175.2s] couple gigabytes is because it contains
[176.7s] a full operating system inside of it.
[179.2s] And the reason we use Docker Compose is
[181.1s] so that it's easier to stop and start
[183.1s] the container without losing your
[184.9s] config. Oh, and by the way, if you don't
[186.6s] want to use Open Router, later in the
[188.5s] video, we'll show you how to get free
[189.9s] inference with Agent Zero. So, make sure
[192.0s] to watch until the end. And by the way,
[193.5s] if you don't have any VPS, what me and
[195.8s] my team use is Hostinger. This is where
[197.8s] we host all of our VPS servers. And
[199.9s] personally, I think the KVM2 plan is
[201.9s] really solid. You can easily run Agent
[204.7s] Zero on this forever. As you can see,
[206.5s] you get two VPU cores, 8 gigs of RAM,
[208.6s] and 100 GB of disk storage. And it's
[211.6s] very, very affordable. So, the reason I
[213.4s] use Hostinger is not only is it super
[215.9s] easy to set up, but also it's one of the
[217.8s] most affordable VPSs out there. Let me
[219.8s] show you. So, just click on choose plan,
[221.5s] and this will take you to the Hostinger
[222.9s] card. Now, here I would recommend you
[224.3s] select the 24-month plan to get the best
[226.4s] deal possible. Now, if you want an even
[228.2s] better deal, just scroll down a bit, go
[229.9s] to the right, and click on have a coupon
[231.4s] code and type in code David for another
[233.6s] 10% off. Then go to the left, select
[236.0s] your server, whatever is closest to you.
[237.8s] Operating system here, select plain OS,
[239.8s] and just click on Ubuntu, latest
[241.5s] version. Confirm. This has the most
[243.2s] tutorials, most support. Once you click
[244.9s] that, scroll back up and click on
[246.3s] continue, which will take you to the
[248.1s] check out page. And all that remains is
[249.7s] just filling out your first name, last
[251.1s] name, and credit card details to buy
[252.9s] your own VPS. And once you purchase your
[254.6s] VPS, it might take a few minutes to set
[257.4s] it up. As you can see, they say three
[259.6s] minutes. So just wait for three minutes
[261.0s] and then I'll show you how to install
[262.7s] Agent Zero. Once your VPS finishes
[264.5s] setting up, click on manage VPS. And
[266.6s] this will take you to the hostinger
[268.1s] panel where you can see all the details
[270.0s] about your server. But what we need to
[271.7s] do is we need to go to top right and
[273.1s] click on this terminal button right
[274.6s] here. And this will give us access
[277.0s] directly to the terminal of the VPS.
[279.0s] Also, this setup is the bare minimum to
[281.0s] make it as simple as possible for you
[282.4s] guys. But if you want to make your Agent
[284.4s] Zero VPS setup as secure as possible, we
[287.4s] just uploaded a more detailed tutorial
[289.4s] on the Agent Zero YouTube channel which
[291.1s] will also be linked below the video.
[292.6s] Right, there it is. Image has been
[293.8s] pulled. Now to check which containers
[295.4s] are running, just type in docker ps and
[297.6s] you can see that we have the agent zero
[299.8s] image. This this container is running
[301.8s] based on this image. So there's one last
[304.1s] thing we need to do. Go back to your
[305.7s] hostinger panel. Scroll to the bottom to
[307.8s] find the IP address of your VPS. Copy
[310.5s] that. Open a new browser. paste that in
[312.8s] and do colon 5080. That's the port. So
[316.1s] that is the last step. You paste in the
[317.8s] IP address and you do colon 5080. Now
[320.0s] you should see the login screen right
[321.3s] here. And this is literally the same
[323.0s] login that you set in the docker
[325.0s] compost, right? So hopefully you didn't
[326.8s] leave it default to admin admin.
[329.3s] Hopefully you changed it. But whatever
[330.8s] you put it as doing that right now and
[333.4s] you should be able to log in to your
[335.0s] agent zero that is hosted on a VPS.
[337.4s] There we go. It's loading. And this is
[339.4s] the agent zero UI. So, it works. But
[342.2s] just to confirm that it works, let's go
[343.5s] to new chat and type in a message. Hey,
[346.6s] who are you? Boom. There we go. It's
[348.6s] responding. And we're using Opus 4.6,
[351.2s] the latest and greatest AI model in the
[352.8s] world inside of Agent Zero hosted fully
[355.6s] on a VPS that we own. Yeah, this is
[358.9s] crazy. Everything is uh everything is
[361.8s] working. The setup is the hardest part.
[364.1s] So, now me and Nick are going to show
[365.6s] you how to use Agent Zero to the fullest
[367.5s] extent and how to give it access to
[369.0s] tools like Nanover Pro. So that agent
[371.4s] zero can really do everything and you
[373.2s] can just talk to it in plain English and
[374.9s] it runs on this VPS and it can control
[376.7s] the whole VPS and do whatever it needs
[379.1s] to do.
[379.5s] >> Hey, I'm Nick. I was the first developer
[381.2s] at Vectal and now I'm helping record the
[383.2s] videos for the agency YouTube channel
[384.8s] and also helping some developer work
[386.3s] there as well.
[387.0s] >> All right. So actually I forgot to
[388.4s] change the models in the settings. So
[389.8s] we're going to do that right now. So if
[391.5s] you go into the settings in the left,
[393.4s] we're going to change the main model as
[395.7s] well as the utility model.
[396.9s] >> Okay. Okay, so here in the settings, if
[398.4s] we click on chat model, uh it defaults
[401.0s] to open router and GPT4.1. So we can
[403.8s] just search for cloud 4.6 and copy the
[407.4s] model name here
[408.2s] >> or whatever other model you want to use.
[409.8s] This is going to be the main model,
[410.9s] right, for chatting. But there's also a
[412.6s] second section.
[413.3s] >> Yeah. Yeah. So here we have the chat
[415.4s] model, uh the utility model, and the web
[417.9s] browser model. I'm going to use four uh
[419.9s] Opus 4.6 for both the chat and the web
[422.2s] browser model. And the utility model,
[424.2s] it's best to use something cheaper and
[426.3s] smaller because this will do, you know,
[428.2s] the uh one-off tasks that the main model
[430.6s] tells it to.
[431.2s] >> And by the way, this is a huge advantage
[433.5s] over Cloudbot, aka OpenClaw, which burns
[437.2s] way more tokens if you give it access to
[439.5s] Opus because it doesn't have clever
[441.9s] delegation of models like this. Agent
[444.2s] zero, you can use Opus and it will cost
[446.4s] you way less money because you can set
[448.6s] up different models for different
[450.1s] things.
[450.6s] >> Yeah, exactly. So for the utility model,
[452.6s] I'm going to go with a cheap alternative
[454.5s] K 2.5
[455.9s] >> really good model
[456.5s] >> which is very cheap yet very capable.
[458.7s] >> Yes.
[459.2s] >> So I'm going to copy this and set it
[461.8s] here as my utility model. If we save it,
[464.6s] we are now able to interact with cloud
[467.3s] 4.6. Um
[469.0s] >> maybe we can send a test message ask
[470.6s] which model it is. We just confirm it.
[473.1s] >> Yeah. Yes. Let me just ask what model
[475.8s] are you?
[477.0s] >> It is. So it analyzed its own config,
[479.3s] right? Yeah, it went through the config
[481.2s] files to find it out. That's not
[482.5s] included in the prompt, but it was able
[484.5s] to use its own file system to find out
[486.9s] what we set it to. And
[488.2s] >> this the power of giving a powerful AI
[490.2s] agent like agent zero full access to the
[492.6s] computer. It can analyze any files. You
[494.6s] don't have to worry that it's going to
[495.5s] mess up your operating system or
[496.6s] whatever because the whole VPS is for
[499.3s] Agent Zero to work with. So even though
[501.8s] it wasn't included in the prompt, it
[503.9s] analyzed the entire file system and
[506.2s] found okay, these are the models. Yeah,
[508.2s] that's really good. So another thing
[510.4s] that we can do with open router is we
[512.6s] can get access to nano banana pro. So
[515.8s] here if I go
[517.6s] >> or any other model or any other tool you
[519.7s] know go ahead.
[520.8s] >> Yeah. Yeah. So here we have this quick
[522.4s] start section with some documentations.
[524.6s] Uh we already created an API key but we
[527.3s] can add this as a secret on agent zero.
[529.6s] So
[530.0s] >> so we're going to explain the secret
[531.5s] management system which also is way more
[533.9s] private and secure than other
[535.8s] alternatives. In other agents, you just
[537.8s] have to send the send the secret into
[540.0s] the chat, right? Which is very bad
[541.8s] practice. In agent zero, it's much
[543.8s] better.
[544.4s] >> So here in the settings, we have the
[546.6s] external services and below here we have
[549.1s] secrets management. So here we have
[551.0s] variable store and secret store. The
[553.4s] secret store uh we can add any variables
[555.8s] here and the agent will be able to know
[558.2s] the variable names but never the
[559.7s] variable values, right? The values will
[561.6s] be hidden from the agent and will not be
[563.8s] added to the context. So this won't be
[565.8s] shared with the external providers but
[567.6s] it will still be able to uh use curl or
[570.0s] python to make requests using the API
[571.8s] keys that we got here. And by the way,
[573.5s] this is just a clear example of one of
[576.0s] the core values of Agent Zero as a
[578.3s] project, which is privacy and security,
[580.5s] right? So Agent Zero is fully built to
[583.0s] be private, open source, secure,
[585.2s] routable locally, and free to use. And
[588.2s] not many other projects can say that.
[590.5s] >> Yeah. So let's leverage this and I'll
[593.0s] create a open router API key variable.
[596.6s] Can say this is equals and paste. Should
[599.8s] I paste this real quickly?
[601.1s] >> Yeah. Yeah. and paste the API key we
[602.9s] just generated for this project. Now,
[604.4s] >> of course, do not share your API keys
[606.0s] publicly, guys. I'm going to revoke this
[607.6s] one before uploading the video. We're
[609.4s] just making it as easy as possible for
[611.0s] you to follow.
[611.9s] >> Yeah, of course. So, here we can create
[614.1s] a new chat. And here in the quick start
[616.6s] section on Open Router, I'm going to
[618.3s] take Python documentation of how to
[620.4s] interact with their API. Copy this and
[622.8s] I'm going to tell agent zero to create a
[625.4s] knowledge file from it. So, here's a
[628.2s] piece of documentation on how to make
[632.3s] requests to nano banana bro through open
[637.2s] router to generate images. I need you to
[643.2s] turn this into reusable knowledge. Save
[647.4s] this as a markdown file that you can
[650.6s] reference. So, here I'm going to paste
[652.7s] the Python code that I copied from the
[654.7s] documentation. So you can see it's
[656.4s] searching memories here. This is uh
[659.0s] going through the knowledge uh files
[661.3s] that it already has. So basically the
[663.2s] knowledge here in agent zero is stored
[665.8s] in the knowledge directory in the
[668.1s] container and everything that gets
[670.0s] indexed and can be searched like a so
[672.6s] you can add your own knowledge files or
[674.5s] do like I'm doing here just telling it
[676.3s] to save something for later reference
[678.3s] and it will have that knowledge on how
[679.8s] to generate images. Yeah. So the model
[681.8s] it uses to search the memories is the
[683.5s] utility model that we set there. So
[686.4s] >> it's using Kim K2 to yeah it's using Kim
[689.4s] K2 to search the memories and now it's
[692.2s] using cloud opus to generate the final
[694.2s] response. All right. So now it has a
[696.3s] knowledge file of how to generate the
[698.6s] image. So I can tell it to use the open
[702.2s] router API key secret that I added to
[707.3s] generate image of of flying
[711.4s] flying cat over Dubai. Let's see how it
[714.7s] performs this. Okay, so you can see here
[717.0s] it's using the uh secret without ever
[720.0s] exposing the actual value. Right? So
[721.6s] this is how the agent sees the secrets.
[723.4s] It sees the secret keyword and then the
[726.5s] variable name without ever adding that
[728.4s] to the context. Let's see.
[730.0s] >> You're never linking your API keys to
[732.2s] external providers like OpenAI,
[734.0s] Anthropic, Google, whatever you use your
[736.2s] API keys stay private on your machine.
[738.1s] >> Yeah, exactly. Okay, so it created two
[741.2s] varants. Let me download one of them.
[743.0s] Oh, there it is. And
[744.6s] >> and here it is flying cat over Dubai.
[747.0s] >> Nice. So, even though it doesn't have a
[749.7s] built-in Narabana Pro, you can easily
[752.4s] tell it to do it and it'll just do a you
[755.0s] know terminal command with kernel and
[757.8s] basically create its own tool. This is
[759.9s] the power of giving an AI agent full
[762.0s] access to Linux. It basically has
[763.8s] unlimited tools.
[765.0s] >> Yeah. And you can do this with any
[766.5s] external API that you want. can copy uh
[768.8s] the documentation, paste it as a
[770.6s] reference and add the secrets in the
[772.3s] secret store and then your agency can
[774.4s] use it. Okay, so one mistake I see it
[777.0s] did when saving the knowledge file, it
[779.4s] saved it to uh root/open router image
[784.1s] generation.ml when it's still able to
[786.4s] find that file if it needs to. But the
[788.3s] right place to save the knowledge is
[789.7s] into the / ao/ user folder that David
[793.1s] that David showed how to map. Okay, so
[795.0s] when David showed you this this gist,
[797.4s] you see that we were mapping some folder
[799.6s] here root/ aent0 to this A0/usr
[803.4s] folder and this is the this is the place
[805.9s] of all of the user owned files in
[807.8s] agent0. So I want to tell agent z to
[810.0s] move that uh document from that into the
[813.0s] user folder. So move our knowledge file
[817.5s] open router markdown instructions from
[821.1s] root to slash AO user user without the e
[827.5s] just usr slashn knowledge
[831.4s] create that directory if needed
[834.4s] >> and by the way this is for files that
[836.2s] are important that need to be referenced
[838.4s] exactly multiple times because agent
[841.3s] zero already has vector database Right?
[844.2s] So yeah,
[845.2s] >> if if something is stored that doesn't
[847.0s] need to be like referenced word for
[848.3s] word, it can just pull up these chunks
[849.8s] automatically. Like you can see that now
[851.4s] it's searching memories, right? It's
[853.0s] doing that with the rack.
[854.9s] >> Yes. And it will automatically index any
[857.4s] file that's in this uh AO
[860.5s] user knowledge uh directory. So you can
[863.1s] adjust your uh knowledge files there,
[865.3s] right? And that's where this the
[866.4s] memories are saved as well. So you can
[868.0s] see it used a tool called memory save
[871.0s] and that's what it used to move it to
[873.0s] the AO user knowledge. So now it did it
[875.5s] the correct way. Okay. So it updated the
[878.0s] memory correctly and now it knew to use
[880.1s] the memory save uh tool. So I think if I
[883.2s] prompted to save this as a memory, it's
[885.7s] better to just say remember this like I
[887.2s] did before, right? If I say save this as
[889.2s] a memory, it will already use the right
[890.7s] path.
[891.2s] >> Yeah. Um so now that we already have the
[893.6s] open router API key another thing that
[895.4s] we can do is add perplexity uh deep
[898.2s] research. So if you search for deep
[900.0s] research son deep research here
[902.8s] >> yeah since both of these are open router
[904.6s] so we already added the open router API
[906.6s] key. So it's very easy to make extend
[909.4s] agent zero and give it more powers.
[911.0s] Right? So now we can give it deep
[912.5s] research. So it already can create the
[914.8s] best images possible pro. Now we give it
[917.4s] deep research for perplexity. So you
[919.0s] don't have to use Google AI studio. You
[920.9s] don't have to use perplexity. Agent zero
[922.7s] will have all of these powers in it.
[925.0s] >> Yes, exactly. So we can do even the same
[927.1s] things. You can go here to the quick
[928.6s] start, get the Python documentation and
[931.3s] go back to agent zero. say now we'll
[934.1s] save a new memory in the knowledge
[937.7s] folder for how to do deep research
[941.9s] for black city I can say also use open
[945.8s] router here are the docs I'm just going
[948.7s] to paste in this documentation and the
[951.3s] idea is basically the right it just has
[953.3s] to use the right model that's why I'm
[955.0s] telling it to create separate memory or
[957.2s] using perplexity for deep research this
[959.2s] will also make it trigger this memory
[960.9s] when I tell it to do deep research
[962.2s] search uh even though I don't mention uh
[964.3s] open routers explicitly right so you can
[966.6s] see it's setting some usage and best
[968.4s] practices as well in the memory so it
[970.2s] knows how to use it efficiently okay and
[972.2s] use the memory save to remember how to
[973.9s] do that in the future boom and now it
[975.9s] knows how to do deep research we can
[977.6s] test it out what should we deep research
[979.8s] here
[980.3s] >> latest OPUS 4.6 model.
[982.3s] >> Oh yeah. Okay. So we can test it out. So
[984.9s] let me just tell it to search do a deep
[988.2s] research on the latest Opus 4.6 model
[993.7s] including benchmarks and relevant news.
[997.3s] >> It literally came out like 1 hour ago.
[999.6s] So you're getting a fresh latest scoop,
[1002.6s] guys.
[1003.7s] >> Yeah. And you can see it's using our
[1006.1s] knowledge, our memory that we just
[1007.6s] created and using the secret without
[1009.0s] ever exposing it. So everything is
[1010.9s] working as expected here.
[1012.9s] >> Yeah. So if you care about privacy and
[1014.2s] security, you really shouldn't be using
[1015.9s] anything else other than agent zero. All
[1017.8s] right, that's crazy guys. We just got
[1019.5s] another news. GBD 5.3 codex released as
[1022.6s] we're recording this. So both Enthropic
[1025.1s] and OpenI released their greatest latest
[1026.6s] models. Now what's interesting is that
[1028.2s] they're taking a different strategy.
[1029.4s] Enthropic is going after office tasks
[1032.5s] and knowledge work. They even hit SWE
[1035.4s] bench bench verified from the benchmarks
[1037.9s] but GPD 5.3 codex is obviously about
[1040.0s] code. So let's see scroll down Nick is
[1041.9s] there any coding related benchmarks here
[1044.5s] because I think
[1045.4s] >> yeah it says SWE bench they
[1047.3s] >> yeah that's the first thing they show so
[1049.0s] very different approach but look at this
[1050.6s] it's it's plateauing that's not a good
[1052.8s] sign there
[1053.5s] >> but this is the first
[1054.4s] >> very close to 5.2 too.
[1055.9s] >> Yes, but at least way less tokens
[1057.5s] though. You can see that the out tokens
[1060.2s] >> are like nearly half. So, it's going to
[1061.7s] be way more price efficient.
[1063.6s] >> But there is some sort of a plateau
[1066.6s] going on in the coding side, right? The
[1069.1s] terminal bench is really good
[1070.4s] improvement. Same with other tool
[1072.1s] calling and the human last exam as well.
[1075.1s] But it's interesting that both of these
[1077.2s] companies cannot really show large
[1079.3s] coding gains. Yes. I think they're both
[1081.6s] focusing on like knowledge works and
[1083.0s] computer tasks. Even though this model
[1084.6s] is named Codeex, which should suggest
[1086.5s] it's coding,
[1087.8s] >> the jump in coding isn't that big. And
[1089.8s] same with Opus 4.6. Actually, Opus 4.6
[1092.7s] is a little bit worse than Opus 4.5 on
[1095.9s] SWE. Obviously, overall, it's going to
[1098.3s] be better because it's better on many
[1099.8s] other benchmarks, but we are seeing some
[1102.3s] level of plateau and that's not good
[1105.0s] news for the stock market, which is
[1106.3s] already already in a nose dive. You
[1109.0s] know,
[1109.1s] >> but at least all of these improvements
[1110.5s] in computer use are good for use with
[1112.6s] agent zero. So that will improve the
[1114.7s] efficiency a lot.
[1115.8s] >> Yeah, for sure. All right, let's stick
[1117.4s] with Opus though. People already know
[1119.2s] how to change the model. And here is the
[1120.8s] output of D research. So look at this.
[1123.0s] Look at the length.
[1124.0s] >> Professional services and knowledge
[1125.7s] work. So it found out the thing that we
[1127.7s] found as well researching. Yeah, look at
[1129.7s] this.
[1130.2s] >> This is perplexity deep research
[1132.1s] executed by agent zero. So you don't
[1134.2s] even have to use perplexity. You can
[1135.8s] just tell agent zero, here's the API
[1137.9s] key. here's how to use it and it will
[1139.5s] use it.
[1140.0s] >> Yeah. 1 million tokens by way of the key
[1141.8s] highlights.
[1142.6s] >> Huge release 1 million token contacts
[1145.0s] window.
[1145.5s] >> Okay. So right now I did everything in
[1147.4s] the root directory and that's because we
[1149.4s] haven't ever created a project here. So
[1152.8s] in agent zero we have this projects
[1154.6s] feature where we can create you know
[1156.9s] projects to separate our work. And each
[1159.9s] project you can give a name. I'm just
[1161.4s] going to call this uh agent zero for
[1164.0s] instance. And if you're familiar with
[1165.2s] projects inside of CH GBT, it's similar
[1167.8s] but even more powerful because you have
[1169.6s] their own directory.
[1170.9s] >> Yes, exactly. So we can set instructions
[1173.3s] here just a description of what the
[1175.1s] project is and instructions that will
[1177.5s] get uh appended in the system prompt. So
[1179.9s] this way you can extend you know the
[1181.5s] system prompt of agency room depending
[1183.2s] on the project that's that's selected
[1185.4s] and here you can enable project specific
[1188.0s] memory and if you do this all of the
[1189.9s] memories that were created in the
[1191.2s] knowledge uh it will be exclusive to the
[1194.2s] project and it won't route the context
[1196.2s] of other projects and other places that
[1197.8s] you're working on. And you can also
[1199.4s] configure the file structure right so
[1201.2s] here you can tell it how it's going to
[1203.5s] structure the files within its uh
[1205.4s] project directory. So remember ag has
[1207.8s] access to uh the computer so it will
[1210.0s] create folders and files and here you
[1211.9s] can struct it on and what files are
[1214.4s] which you can add documentation here for
[1217.0s] u what's important and you also have the
[1219.4s] same secrets uh store but for projects
[1222.6s] right so you can have a different open
[1224.2s] router key for this specific project and
[1226.9s] this will take precedence over the
[1228.8s] general secrets
[1230.0s] >> so for example set up agent zero for a
[1232.2s] company and then have different projects
[1233.8s] for different people and set different
[1235.8s] API AI keys and instructions for
[1237.3s] different employees with each one being
[1239.4s] a different role at your company.
[1240.8s] >> Exactly.
[1241.4s] >> Yeah. So, as as you can see guys, like
[1243.0s] the project feature is way more advanced
[1245.0s] in than any other AI agent, right? Like
[1247.4s] nobody has detailed projects like this.
[1250.6s] >> Yeah. And you can see here that it's
[1252.2s] it's created a folder in the AOSR
[1255.7s] uh folder that we mentioned inside
[1257.3s] projects. And here's the project name.
[1259.3s] So all of the outputs that we tell it to
[1261.8s] generate will now be organized in this
[1263.3s] folder rather than in the roots
[1264.9s] directory. save this. Uh and then one
[1267.9s] interesting thing about projects as well
[1269.5s] is that you can activate them at any
[1271.4s] point. So here in the chat that we are
[1274.2s] we can switch between projects, right?
[1276.2s] And we can start in a project but then
[1277.9s] switch to a different project if we have
[1279.9s] to do some different type of work. U for
[1282.0s] instance if we had a coding project but
[1284.0s] then we need the context of that
[1285.8s] conversation for content creation, we
[1287.7s] can switch to a content creation project
[1289.8s] without losing the conversation history.
[1291.8s] And again, most tools and AI agents
[1294.2s] don't let you do this. You have to
[1295.8s] create a new chat if you have to switch
[1297.2s] to the other project. You cannot do
[1298.9s] advanced context engineering like this.
[1300.8s] >> Yeah, that's true.
[1301.6s] >> All right. So, now we're going to show
[1302.6s] you how to actually get free inference
[1304.5s] with the agent zero API.
[1306.2s] >> Yeah. So, that's another thing that you
[1307.7s] can do. Uh agent zero has its own token
[1310.6s] and the utility of the AOT token is for
[1313.2s] distributed governance. So this allows
[1315.3s] people to vote on future futures and you
[1317.8s] know decide a bit of the way the
[1319.4s] project's heading and also uh we offer
[1322.1s] free inference through the agent zero
[1323.9s] API.
[1324.5s] >> Yeah. We also like never promote this so
[1326.7s] very few people know about this but now
[1328.8s] we're going to show you how you can get
[1330.4s] free inference if you hold agent zero
[1332.6s] token.
[1333.2s] >> Yeah. So you'll need a MetaMask wallet
[1335.4s] or actually any web3 wallets installed
[1337.4s] and some AOT in your wallet. But then
[1339.8s] once you come here to the agent zero
[1341.7s] site it's agent-zero.ai. AI,
[1344.1s] >> you're going to link the Asian zero
[1345.3s] website below the video.
[1346.6s] >> And here at the top right, you can click
[1347.9s] to connect your wallet and this will
[1349.6s] bring up the web3 connector and you can
[1352.3s] sign in and this will bring up MetaMask
[1354.6s] or any web 3 wallet that you use. So you
[1356.7s] have to unlock and confirm this. And
[1358.8s] here it will automatically detect how
[1361.1s] much AOT you have. And you'll see that
[1363.6s] we have the option to stake some value
[1365.6s] in AOT, right? So staking this is what
[1368.2s] allows you to get the free inference.
[1369.8s] You get free inference based on how much
[1371.7s] AOT you have staked. And here, if you
[1374.2s] click add stake, you'll see a form.
[1376.8s] You'll be brought to a form. I encourage
[1378.3s] you to read all of the terms and, you
[1380.6s] know, follow this through mindfully. And
[1382.7s] you can choose how much to stake based
[1384.8s] on your current balance. And then you
[1386.6s] can choose the lock time. So you can
[1388.4s] lock this stake for longer and this will
[1390.7s] increase the stake score, right? So if
[1393.3s] you lock it for no time, you can
[1394.9s] withdraw it at any point, but then the
[1397.0s] stake score will be exactly the amount
[1398.8s] of AOT you staked. But if you increase
[1401.1s] this uh this lock time, uh your stake
[1404.0s] score will be multiplied. But if you
[1405.9s] lock in the project, you can lock your
[1408.3s] tokens for you know half a year, a year
[1410.7s] and you'll get more inference because of
[1412.7s] the multiplier.
[1413.7s] >> Yes, exactly. Just be mindful that this
[1415.5s] will prevent you from withdrawing this
[1417.3s] these funds, right? That's what make
[1418.6s] this makes this powerful. And then you
[1421.2s] can just create allowance on your wallet
[1422.8s] to approve this. Going to confirm and in
[1425.7s] a second it will detect it here in the
[1427.4s] agency website. This reads the
[1429.4s] blockchain in real time. So it will
[1431.2s] confirm as soon as it hits the
[1432.7s] blockchain. You can see the allowance is
[1434.8s] ready and we can continue. Okay. So when
[1436.9s] you reach here, you can just hit stake
[1438.8s] now and approve it in your MetaMask
[1440.4s] wallet. I'm not going to restake it
[1442.1s] because I already have some AOT staked.
[1443.8s] If I close it, you see I have 41 AOT
[1447.1s] staked. So if you go back,
[1448.6s] >> staking is what gives you the inference.
[1450.6s] >> Yes, exactly. And you can stake without
[1453.1s] locking it and you'll still get free
[1455.0s] inference, but of course locking it uh
[1457.1s] multiplies the value, right?
[1458.7s] >> Yes. So this is our way of adding
[1461.0s] utility to the token.
[1462.3s] >> Yes, exactly. So here in the website at
[1464.4s] the top right, you can click your wallet
[1466.2s] and click API dashboard. And you'll see
[1468.8s] I have $8 of free daily API credits,
[1472.6s] >> which is not a small amount, right? Like
[1475.0s] if you think about it, unless you're
[1477.0s] using the most expensive models like
[1478.5s] aggressively, you can, you know, if
[1480.2s] you're using like Kim K2.5 and Gemini 3
[1483.4s] flash and like powerful models that are
[1486.5s] more cost efficient than Opus, you would
[1488.3s] basically never run out.
[1489.6s] >> Yeah. Uh using Kim K 2.5, I've never hit
[1492.3s] my daily order with this amount.
[1494.6s] >> Yes. So that's a crazy idea. Like
[1495.9s] instead of people paying $200 for a
[1498.2s] month for OpenAI, $200 a month for CL
[1500.8s] code, if you stake some AOT, you can
[1503.8s] have free daily inference and use
[1506.2s] basically models that are just as
[1507.8s] powerful for like next to nothing. So
[1510.6s] here you can scroll down and you'll see
[1512.8s] there's an LLM API key. If you don't
[1515.0s] have it, you have a button to generate
[1516.6s] it and you can generate that. So then
[1518.6s] you can copy this API key you see here
[1520.7s] and go back to agent zero and in the
[1523.6s] settings in the external services the
[1526.0s] same way we set the open AI API key we
[1528.2s] have this agent zero Venice AI at the
[1530.4s] beginning and we can paste that key
[1532.4s] here. Okay.
[1533.8s] >> Yes. So paste that in the first agent
[1535.5s] zero Venice API.
[1537.0s] >> Yes. And then we can save that and oh
[1539.7s] actually back in the settings we need to
[1541.3s] change the models. Right. Right. So we
[1543.0s] can use any uh AI model that Venice
[1545.5s] offers that Venice offers and they have
[1547.6s] a lot of uh open source models but they
[1549.9s] also have the bigger models like Gymnite
[1551.7s] 3 Pro you know cloud sonets 4.5 Opus 4.5
[1555.8s] >> yeah they basically all the models
[1557.4s] coming
[1558.2s] >> yeah 46 will be there in a few days for
[1560.1s] sure.
[1560.6s] >> Yeah. So I'm even going to demo it with
[1562.6s] cloud opus to show you guys. So back in
[1565.4s] agent zero.
[1566.3s] >> So it's not like you have to use bad
[1567.8s] models, right? Let's make it very clear.
[1570.2s] You can use the best possible models
[1572.6s] when you hold AOT and when you stake it
[1575.2s] and you get daily free inference.
[1577.1s] >> And if you want to save some costs even
[1578.6s] using this uh bigger models, you can uh
[1581.3s] lower the context window here. So you
[1583.0s] don't spend you know long contexting
[1585.4s] message history, but you can still get
[1586.9s] the value out of the models. Oh yeah,
[1588.4s] and here we also need to change the
[1589.9s] provider. So the first one, agency of
[1592.4s] Venice AI, is what will enable us to use
[1594.5s] the free inference. And you can also
[1596.1s] change the utility and a browser model,
[1599.6s] but I'm just going to leave it on open
[1601.0s] router to test. And I'm going to tell it
[1603.1s] to the summary of our conversation so
[1606.3s] far. And we'll see it's
[1608.6s] >> maybe check the dashboard out so we can
[1610.1s] see your credits for the quota
[1613.0s] >> dashboard. Okay. Didn't even use
[1614.6s] anything yet. Okay. Okay. So, I ask it
[1616.2s] to give me a summary of our conversation
[1618.6s] and it's accurately summarizing it with
[1621.4s] our free inference from uh the agency
[1624.3s] API. Go back to the API dashboard and
[1627.0s] refresh it. You can see I use just a s.
[1630.4s] >> Yeah, because we use opus. It's
[1631.8s] obviously the most expensive model, but
[1634.2s] uh yeah, this is how you can use agent
[1636.4s] zero for free. If you hold some tokens,
[1638.3s] you can stake them on the website and
[1640.7s] get daily free inference. And most
[1643.4s] people don't even know about this
[1644.3s] because we don't want to promote the
[1646.2s] token and you know turn it into a crypto
[1648.3s] project. So we focus on the AI side and
[1650.7s] making a great product. But if you do
[1653.4s] want to participate and have some
[1655.7s] utility, this is how you can get free
[1657.4s] inference. Oh, and another thing about
[1658.6s] the agent zero API is that we do not
[1661.0s] train on your data. So unlike OpenAI and
[1663.2s] Enthropic, we don't train AI models on
[1665.4s] your data and we don't even store any
[1666.9s] chats. So the agent zero API is fully
[1669.3s] private, completely secure and this is
[1672.3s] the whole principle of agent zero. It's
[1674.1s] built to be an open source project with
[1675.5s] privacy in mind, security in mind that
[1677.6s] is runnable locally and that is free to
[1679.7s] use. So we will never steal your data
[1682.2s] and we we don't even train models,
[1684.3s] nothing like that, which is something
[1685.8s] that obviously every other company does.
[1687.8s] And yeah, that's it. This is how you can
[1689.4s] run agent zero on a VPS. So if you enjoy
[1691.7s] this video, make sure to subscribe and I
[1694.0s] wish you guys a productive week.
```

</details>
