# 课程配音稿（中英对照）

**源文件**：`斯坦福llm01.md`
**总时长**：00:13:09,000（789.0 秒）
**段落数**：789
**转录**：Whisper small  |  **翻译**：qwen-plus

---

## 🎙️ 分段配音稿（中英对照）

| # | 时间 | 英文原文 | 中文翻译 |
|:-:|:-----|:---------|:---------|
| 1 | 00:00:00,000 - 00:00:13,120 | Cool. Hello everyone and welcome to CME 295, Transformers and large language models. | 很好。大家好，欢迎来到CME 295课程：Transformer与大语言模型。 |
| 2 | 00:00:13,120 - 00:00:19,840 | So my name is Afshin and I will be teaching this class with Sherwin who's in the back. | 我叫阿夫辛，将与坐在后排的谢尔温共同讲授本课程。 |
| 3 | 00:00:19,840 - 00:00:28,840 | And before I start, I'm just going to introduce ourselves. So we're twin brothers and we actually | 开始之前，我先简单介绍一下我们自己。我们是双胞胎兄弟，实际上 |
| 4 | 00:00:28,840 - 00:00:33,880 | had kind of a similar background. So we both went to a school in France called | 拥有类似的成长背景。因此，我们俩都曾就读于法国一所名为 |
| 5 | 00:00:33,880 - 00:00:40,440 | Saint-Paul-Paris and then we each went our way. So on my end I went to MIT and then Sherwin went | 巴黎圣保罗中学的学校，之后便各自走上不同道路。就我而言，我去了麻省理工学院（MIT），而谢尔温则 |
| 6 | 00:00:40,440 - 00:00:49,800 | to Stanford to do the CME Masters program. And after that, I guess our industry background is | 前往斯坦福大学攻读计算与数学工程（CME）硕士项目。此后，我想我们的行业背景是 |
| 7 | 00:00:49,800 - 00:00:55,400 | very similar as well. So I first went to Uber and then Sherwin came to Uber as well and then | 也非常相似。因此，我首先加入了优步（Uber），随后谢尔温（Sherwin）也加入了优步； |
| 8 | 00:00:55,400 - 00:01:01,640 | Sherwin left to Google and I went to Google. And then very recently I joined Netflix and Sherwin | 接着谢尔温离职去了谷歌（Google），我也加入了谷歌。而最近，我加入了网飞（Netflix），谢尔温 |
| 9 | 00:01:01,640 - 00:01:08,440 | joined Netflix as well and we've been working on large language models. So yeah, I guess we have | 也同样加入了网飞，我们一直在从事大语言模型的相关工作。所以是的，我想我们确实有 |
| 10 | 00:01:08,440 - 00:01:16,040 | like technical backgrounds and mostly oriented towards LLMs. Okay, so why are we doing this class? | 例如具备技术背景，且主要面向大语言模型（LLM）。 |
| 11 | 00:01:17,320 - 00:01:23,400 | So since 2020, Sherwin and I have been specializing in NLP and we've been giving this class | 自2020年起，谢尔温和我一直专注于自然语言处理（NLP），并开设了这门课程， |
| 12 | 00:01:24,120 - 00:01:32,920 | in the format of a workshop that was done in a yearly basis. So in 2021, 2022, 2023, 2024, | 以年度工作坊的形式进行。因此，该课程分别于2021年、2022年、2023年和2024年举办。 |
| 13 | 00:01:33,640 - 00:01:41,960 | child GPD came in 2022 and suddenly there was a lot of interest for LLMs. And so it's actually | 子代GPD于2022年问世，随即引发了人们对大语言模型（LLM）的极大兴趣。因此，实际上 |
| 14 | 00:01:41,960 - 00:01:50,440 | last spring that we started to offer this class as a Stanford course that is now called CME295. | 我们正是在去年春季首次将本课程作为斯坦福大学课程开设，现命名为CME295。 |
| 15 | 00:01:51,160 - 00:02:01,160 | And this is the second instance. So what can you expect from this class? So first of all, | 这是该课程的第二期。那么，您可从本课程中期待哪些内容呢？首先， |
| 16 | 00:02:01,880 - 00:02:09,960 | LLMs are basically everywhere now. And I guess our goal here is twofold. So the first one is | 大型语言模型（LLM）如今几乎无处不在。我想，我们在此的目标有两方面。第一个目标是 |
| 17 | 00:02:10,840 - 00:02:16,760 | to learn about the underlying mechanism that makes all this work. And we're going to see the | 了解支撑这一切运行的底层机制。我们将学习 |
| 18 | 00:02:16,760 - 00:02:23,720 | transformer, which is the foundational architecture that makes all this work. And then the second | “Transformer”模型，即支撑这一切运行的基础架构。第二个目标则是 |
| 19 | 00:02:23,720 - 00:02:32,840 | thing is to know how these LLMs are trained and where they are applied. So in case you're still | 关键在于了解这些大语言模型（LLM）是如何训练的，以及它们被应用于哪些领域。 |
| 20 | 00:02:32,840 - 00:02:39,880 | wondering if this class is good for you, I would say that this class is great for people who just | 因此，如果你仍在犹豫这门课程是否适合你，我想说，这门课程非常适合对这一领域普遍感兴趣的人， |
| 21 | 00:02:39,960 - 00:02:45,480 | in general have an interest in this field, either because you wanted to make it your | 无论你是想将其作为自己的职业方向，还是出于其他原因。 |
| 22 | 00:02:46,120 - 00:02:52,680 | career goal, if you want to be a research scientist or an ML scientist, or if you want to | 职业目标：如果你希望成为一名研究人员或机器学习科学家，或者 |
| 23 | 00:02:53,320 - 00:02:59,640 | develop like a personal project that relies on LLMs to some extent, to just like knowing the | 开发一个在某种程度上依赖大语言模型（LLM）的个人项目，那么至少需要了解 |
| 24 | 00:02:59,640 - 00:03:05,880 | caveats, I guess what works, what doesn't. Or just say if you're in a separate field | 其局限性，即哪些方法有效、哪些无效。又或者，假设你从事的是其他领域 |
| 25 | 00:03:05,880 - 00:03:12,680 | and you just want to know how this whole AI, JNAI, LLMs thing works and how you can apply it to your | 你只想了解整个AI、JNAI及大语言模型（LLM）的运作原理，以及如何将其应用于你的领域。 |
| 26 | 00:03:12,680 - 00:03:22,760 | domain. Okay, so now in terms of prerequisites, I would say that at a very minimum, you should have | 好的，那么就先决条件而言，我建议至少应具备一些机器学习（ML）基础知识，例如基本了解模型如何训练、什么是神经网络等。 |
| 27 | 00:03:22,760 - 00:03:30,840 | some foundations in ML, like basically know whether how a model is trained, what a neural network is, |  |
| 28 | 00:03:31,800 - 00:03:38,200 | and also some basics in linear algebra, so basically how matrices are multiplied, for instance. | 还包括线性代数的一些基础知识，例如矩阵如何相乘。 |
| 29 | 00:03:39,160 - 00:03:46,200 | But even if you have kind of a developing, I guess, competency in these fields, I guess it's fine, | 但即使你在这些领域仅具备初步的、正在发展的能力，我想也完全没问题， |
| 30 | 00:03:46,200 - 00:03:51,640 | we still be here to help you out. I guess this is like the ideal set of prerequisites. | 我们仍会在此为你提供帮助。我想这便是理想的先修知识要求。 |
| 31 | 00:03:52,440 - 00:04:02,280 | Cool, so still on the logistics, so this class will be held every Friday from | 很好，接下来仍讨论课程安排事宜：本课程每周五举行， |
| 32 | 00:04:02,280 - 00:04:06,680 | 3.30 to 5.20, and it will be held here. | 时间为下午3:30至5:20，地点就在这里。 |
| 33 | 00:04:09,880 - 00:04:17,640 | So this class is two units, and you have the choice to either take it as a letter or a credit, non-credits. | 本课程计两个学分，你可以选择以成绩（字母等级）或学分（非学分制）方式修读。 |
| 34 | 00:04:18,040 - 00:04:22,520 | So as you could tell from the setup, we're basically recording this class, | 因此，从课程安排中您就能看出，我们基本上正在录制本节课， |
| 35 | 00:04:23,240 - 00:04:29,560 | and if you cannot, for some reason, attend this time, this slot, we'll make sure we're driven to | 如果您因某种原因无法在当前时段参加，我们将确保将录播视频 |
| 36 | 00:04:31,000 - 00:04:36,520 | make the recordings available either tonight, like every Friday night or on Saturday. | 于今晚（即每周五晚上）或周六提供给大家。 |
| 37 | 00:04:38,520 - 00:04:46,280 | So in terms of the grades, so what we're doing for this quarter is to have two exams, | 因此，就成绩评定而言，本季度我们将安排两次考试， |
| 38 | 00:04:47,240 - 00:04:55,240 | so one is the midterm, which will be happening during our fifth instance, which is October 24th. | 其中一次为期中考试，将于我们的第五次课举行，即10月24日。 |
| 39 | 00:04:56,440 - 00:05:05,880 | And then the second exam will be the final exam, which will be held in the week of December 8th, | 另一次为期末考试，将于12月8日当周举行。 |
| 40 | 00:05:05,880 - 00:05:09,720 | so the date is still TBD, so we'll let you know. | 因此日期尚未确定，我们后续会通知您。 |
| 41 | 00:05:10,200 - 00:05:20,120 | Cool, so every time we have a lecture, we'll be posting the slides and the recordings on the website, | 好的，每次讲座结束后，我们都会将幻灯片和录播视频上传至网站， |
| 42 | 00:05:21,320 - 00:05:26,040 | and in case you're interested, we also have the syllabus in there, so you can know a little bit | 如果您感兴趣， syllabus（课程大纲）也已放在网站上，供您提前了解相关内容。 |
| 43 | 00:05:26,040 - 00:05:34,360 | what are the topics that we'll be talking about, and the class textbook is the Super Study Guide, | 我们将讨论哪些主题？本课程的教材是《超级学习指南》。 |
| 44 | 00:05:34,360 - 00:05:38,360 | Transformer and LMS, so we have a copy here in case you want to take a look. | 《Transformer与大语言模型》（LMS），我们这里有一本，供你们随时查阅。 |
| 45 | 00:05:39,720 - 00:05:44,680 | So yeah, I guess a lot of the concepts that we have in this class will actually be in the book, | 因此，没错，本课程涉及的许多概念实际上都会在该书中出现。 |
| 46 | 00:05:44,680 - 00:05:47,880 | so I guess it's a helpful way to follow this as well. | 因此，我认为这也是一个有助于跟进本课程的方法。 |
| 47 | 00:05:50,200 - 00:05:56,760 | And also we did some kind of very short condensed version of the school class that we called | 此外，我们还制作了一种极为简短精炼的课堂内容摘要，我们称之为 |
| 48 | 00:05:57,320 - 00:06:03,800 | the VIP Cheat Sheets, so this one is available on GitHub in case you're interested, and yeah, | “VIP速查表”，该资料已上传至GitHub，若您感兴趣可随时查阅。 |
| 49 | 00:06:04,360 - 00:06:06,600 | also translated into a number of languages now. | 目前也已翻译成多种语言。 |
| 50 | 00:06:07,960 - 00:06:13,800 | By the way, if your language is not there, let us know, and yeah, happy to work on that as well together. | 顺便说一句，如果您的语言尚未包含在内，请告诉我们，我们很乐意与您共同推进该语言版本的翻译工作。 |
| 51 | 00:06:16,120 - 00:06:21,080 | Okay, cool. I think it's the last things on the logistics part, so in terms of announcements, | 好的，很好。我认为这是物流部分的最后一项内容，接下来是关于公告事项的说明： |
| 52 | 00:06:21,080 - 00:06:26,840 | we'll be posting things on Canvas. In case you have any questions, you can of course reach out to us, | 我们将在Canvas平台上发布相关资料。如果您有任何问题，当然可以随时联系我们， |
| 53 | 00:06:27,880 - 00:06:33,480 | but there is also a tab on Canvas that's called EDD, I'm sure you're familiar. | 此外，Canvas上还有一个名为“EDD”的标签页，我相信您对此应该很熟悉。 |
| 54 | 00:06:34,360 - 00:06:38,760 | So you just click on that, just post your question, and then Shervin and I will be responding. | 您只需点击该标签页，直接发布您的问题，随后谢尔文和我将予以回复。 |
| 55 | 00:06:41,080 - 00:06:46,200 | And yeah, I guess to reach out to us, you have this mailing list, or just like, | 是的，我想联系我们的方法就是这个邮件列表，或者干脆…… |
| 56 | 00:06:46,200 - 00:06:48,760 | you know, we're just two, so just fingers. | 你知道，我们只有两个人，所以直接发邮件就好。 |
| 57 | 00:06:51,400 - 00:06:56,840 | Cool, so on the logistics, do we have any questions so far? And one thing I forgot to mention | 好的，关于后勤安排，目前大家有什么问题吗？另外，我忘了提一件事 |
| 58 | 00:06:57,400 - 00:06:59,960 | is that given that we're recording this class, | 既然我们正在录制本节课， |
| 59 | 00:07:00,680 - 00:07:07,560 | I guess if you're asking a question, it may not be super clear for the viewer what your question was, | 我想，如果你提出问题，观众可能不太清楚你问的是什么， |
| 60 | 00:07:08,200 - 00:07:13,800 | so I'm going to make an effort to just repeat your question. It will sound weird, but yeah, | 所以我会尽量重复一遍你的问题。听起来可能有点奇怪，但确实如此， |
| 61 | 00:07:13,800 - 00:07:19,400 | try to not forget. But yeah, so yeah, any questions so far on the logistics? | 尽量别忘记。不过，是的，那么到目前为止，关于后勤安排大家有什么问题吗？ |
| 62 | 00:07:21,320 - 00:07:23,320 | Yeah. | 是的。 |
| 63 | 00:07:23,320 - 00:07:33,480 | So the question is whether they're like coding parts in the exams, so the answer is no. | 问题是考试中是否包含编程部分，答案是否定的。 |
| 64 | 00:07:34,040 - 00:07:40,040 | So the exams will purely focus on concepts that we see in class, and actually it's not meant to, | 因此，考试将完全聚焦于我们在课堂上讲解的概念，实际上它并非旨在 |
| 65 | 00:07:40,040 - 00:07:45,080 | you know, trap you. So I guess if you follow the class, if you know, you see the slides and like | 为难你们。所以，我想只要你们跟上课程进度，熟悉课件内容， |
| 66 | 00:07:45,080 - 00:07:49,240 | the concepts that we see should be fine. Yeah. | 并掌握我们所讲授的概念，就应当没有问题。是的。 |
| 67 | 00:07:53,480 - 00:07:59,160 | Oh yeah, the question is if you're waitlisted, what do you do? I think, so by experience, you know, | 哦，对了，问题是：如果你被列入候补名单，该怎么办？据我经验来看， |
| 68 | 00:07:59,160 - 00:08:04,280 | a lot of people will kind of finalize their schedule, some people will drop, some won't. | 很多人会最终确定自己的课表，有些人会退课，有些则不会。 |
| 69 | 00:08:04,280 - 00:08:08,840 | In case you're still waitlisted, you know, come talk to us, but I'm pretty confident, | 如果你仍处于候补名单上，请务必来和我们沟通。不过我很有信心， |
| 70 | 00:08:08,840 - 00:08:11,640 | you know, it's going to be okay because I think the waitlist right now is like six. | 你知道，一切都会顺利的，因为目前等候名单上只有六个人。 |
| 71 | 00:08:12,680 - 00:08:16,120 | So yeah, things should be fine. Cool. Yeah. | 所以是的，一切应该都没问题。很好。是的。 |
| 72 | 00:08:17,080 - 00:08:23,560 | They will be on the websites and we'll make sure to also post it in Canvas. | 它们将发布在网站上，我们也会确保同步上传至Canvas平台。 |
| 73 | 00:08:23,560 - 00:08:31,080 | Yeah. So the question was where the slides and they're on the websites. Cool. Yeah. | 是的。所以问题是幻灯片放在哪里，它们已上传至网站。很好，是的。 |
| 74 | 00:08:39,080 - 00:08:43,400 | So question is on the waiting of the exams. So yeah, there is no homework. | 接下来的问题是关于考试安排。是的，没有作业。 |
| 75 | 00:08:44,120 - 00:08:51,560 | So 50% is midterm, 50% is final and no grades, I mean, no wait are from that. | 因此，50%的成绩来自期中考试，50%来自期末考试，且没有其他评分项，也就是说，没有其他权重。 |
| 76 | 00:08:52,760 - 00:08:56,120 | And in particular, I mean, if this slide is conflicting with something, | 尤其是，我的意思是，如果这张幻灯片与某些内容存在冲突， |
| 77 | 00:08:56,120 - 00:09:02,360 | just keep in mind that we are recording this. So it's fine if you, if you cannot attend, | 请记住，我们正在录制本次会议。因此，若您无法出席，也完全没问题， |
| 78 | 00:09:02,360 - 00:09:06,760 | let's say, yeah. Sorry. | 比如说，嗯……抱歉。 |
| 79 | 00:09:07,560 - 00:09:15,000 | Oh, is the question that the final is about just a second half of the class? | 哦，问题是期末考试只涵盖课程的后半部分内容吗？ |
| 80 | 00:09:16,280 - 00:09:21,240 | We've not, we have not written the exam yet, but I think this is something we're thinking of. | 还没有——我们尚未出好考卷，但我觉得这是我们在考虑的事情。 |
| 81 | 00:09:21,240 - 00:09:25,720 | So yeah, the final is probably going to be the second half, about the second half of the topics. | 所以是的，期末考试很可能只涉及后半部分，即大约一半的主题内容。 |
| 82 | 00:09:29,560 - 00:09:35,240 | Cool. Okay. Long story short, 50% midterm, 50% exam, final exam, | 很好。好的。简而言之，期中考试占50%，期末考试占50%， |
| 83 | 00:09:36,040 - 00:09:43,560 | and yeah, it's a fun class. Cool. So with that, I'm going to just slowly start the class. | 没错，这是一门很有趣的课程。很好。那么，接下来我就慢慢开始上课。 |
| 84 | 00:09:44,440 - 00:09:48,680 | So another thing that I want to mention was every time we're talking about something, | 还有一点我想提一下：每次我们讨论某个话题时， |
| 85 | 00:09:49,480 - 00:09:54,600 | you will see that at the bottom of the slide, there will be a source. It's mostly for, so first | 您会在幻灯片底部看到一个资料来源标注。其主要用途有二：首先， |
| 86 | 00:09:54,600 - 00:10:02,360 | to credits whatever we're voting, but also for you to kind of dig into those material a little | 用于标明我们所引用内容的出处；其次，也方便您在感兴趣时进一步深入查阅相关资料， |
| 87 | 00:10:02,360 - 00:10:07,240 | bit more in case you're interested, because of course we have only like two hours per week | 因为我们每周仅有约两小时的学习时间。 |
| 88 | 00:10:07,240 - 00:10:13,560 | and we're going to have nine or 10 weeks. So there's nowhere near the, you know, enough time for us | 我们将有九到十周的时间。因此，时间远远不够，你知道的，根本不足以覆盖全部内容。 |
| 89 | 00:10:13,560 - 00:10:21,480 | to cover everything. And the second disclaimer is you will see that the field is full of | 第二个免责声明是：你们会发现该领域充斥着各种缩写词。 |
| 90 | 00:10:21,480 - 00:10:29,080 | abbreviations. So I myself was completely scared of them when I started, but hopefully by the end | 所以，当我刚开始时，自己也完全被这些缩写词吓到了，但希望到课程结束时 |
| 91 | 00:10:29,080 - 00:10:34,360 | of the class, you will have a mental mapping of what these abbreviations mean, respect to what | 本课程中，您将对这些缩写的含义形成一种心理映射，明确它们各自所对应的含义。 |
| 92 | 00:10:34,360 - 00:10:39,480 | they correspond to. So yeah, so if you have that mental mapping towards the end of the class, then | 因此，是的，如果您在课程结束时已建立起这种心理映射，那么 |
| 93 | 00:10:39,480 - 00:10:48,200 | we'll know we did a good job. So with that, let's start. And I guess we will start at the very | 我们就知道自己做得很好了。那么，言归正传，我们这就开始。我想，我们将从最基础的内容入手。 |
| 94 | 00:10:48,200 - 00:10:57,160 | high level, because I would just assume that, I guess we're starting from scratch. And we're going | 高层次而言，因为我理所当然地认为，我们大概是从零开始。接下来我们将 |
| 95 | 00:10:57,240 - 00:11:04,760 | to talk about NLP in general. So NLP is going to be our first abbreviation. So NLP stands for | 普遍性地探讨自然语言处理（NLP）。因此，NLP 将是我们第一个缩写词。NLP 代表 |
| 96 | 00:11:04,760 - 00:11:12,600 | natural language processing. And it is a field that is around like manipulating texts, just | 自然语言处理。它是一个专注于文本处理的领域，即对文本进行操作，仅 |
| 97 | 00:11:12,600 - 00:11:20,920 | computing things with text. And at a very high level, can basically classify NLP tasks into three | 使用文本进行计算。从非常宏观的层面来看，基本上可将自然语言处理（NLP）任务分为三类。 |
| 98 | 00:11:20,920 - 00:11:29,160 | buckets. So the first bucket is what we call classification. So we have an input text as an | 这三类可形象地称为“三大类别”。第一类是我们所称的分类任务。我们以一段输入文本作为 |
| 99 | 00:11:29,160 - 00:11:38,120 | input. And then what we want is to predict something. So one example is you have a movie review, and | 输入，目标则是预测某个结果。例如，你有一条电影评论， |
| 100 | 00:11:38,120 - 00:11:44,680 | you want to predict whether the sentiment is positive, negative or neutral. So that's one | 你需要预测情感是正面、负面还是中性。这就是一个例子。 |
| 101 | 00:11:44,680 - 00:11:51,320 | example. You can also have intent detection, just knowing what, for instance, the person | 你还可以进行意图识别，即仅需判断说话人（例如）想做什么。 |
| 102 | 00:11:51,320 - 00:11:56,840 | wants to do. So let's suppose you say, I want to create an alarm for tomorrow. So the intent here | 比如，假设你说：“我想为明天设置一个闹钟。”那么此处的意图就是 |
| 103 | 00:11:56,840 - 00:12:03,640 | is create an alarm. So also to detect the language. So for instance, if you write in French, you want | 是创建一个警报，同时也用于检测语言。例如，如果您用法语书写，您希望 |
| 104 | 00:12:03,640 - 00:12:13,480 | to detect that text is in French. Topic modeling. The second category is what we call multi-classification. | 检测出该文本为法语。主题建模。第二类是我们所称的多分类。 |
| 105 | 00:12:14,120 - 00:12:20,440 | So we still have a text as input. But this time, we predict more than one thing. | 此时，我们仍以文本作为输入，但这次预测的结果不止一项。 |
| 106 | 00:12:21,480 - 00:12:27,560 | So you have a number of tasks in that bucket as well. So one that is very popular is called | 因此，该类别中也包含若干项任务。其中一项非常流行的任务被称为 |
| 107 | 00:12:27,560 - 00:12:37,240 | named entity recognition, aka NER. So what that task does is, given an input text, | 命名实体识别（简称NER）。该任务的作用是：针对一段输入文本， |
| 108 | 00:12:37,240 - 00:12:43,160 | we want to basically label some specific words, like for instance, identifying whether something | 我们需对某些特定词语进行标注，例如识别某词是否为某一类实体。 |
| 109 | 00:12:43,240 - 00:12:51,480 | is a location or a time and so on. And then you have some other tasks as well that are a little | 是一个地点、时间等。此外，您还有一些其他任务，这些任务在语言学方面稍多一些。 |
| 110 | 00:12:51,480 - 00:12:56,840 | bit more on the linguistic side. I think they're less trending now, but I guess 10 years ago, | 我认为目前这类任务的关注度已有所下降，但我想大约十年前， |
| 111 | 00:12:56,840 - 00:13:02,760 | it was something that people would study a lot. So part of speech tagging, which is about just | 这类任务曾是人们深入研究的重点之一。例如词性标注，即对词语进行词性分类。 |
| 112 | 00:13:02,760 - 00:13:10,040 | figuring out which word is a noun, a verb, etc. Or some parsing related tasks, so dependency | 判定某个词是名词、动词等，或执行一些与句法分析相关的任务，例如依存句法分析 |
| 113 | 00:13:10,040 - 00:13:18,920 | or constituency parsing. And then the last bucket, which is very popular these days, | 或成分句法分析。接着是最后一个类别，即生成类任务，近年来非常流行， |
| 114 | 00:13:18,920 - 00:13:27,320 | is the generation bucket. So you have the text as inputs, and you also have text as outputs. | 也就是以文本为输入，同时以文本为输出。 |
| 115 | 00:13:28,120 - 00:13:33,320 | And here the length can be variable, meaning you don't know what the length of your output text will | 此处的长度可以是可变的，意味着你事先无法确定输出文本的长度。 |
| 116 | 00:13:34,200 - 00:13:40,040 | be beforehand. So here you have several tasks. So for instance, you have machine translation, | 因此，此处包含多项任务。例如，机器翻译任务， |
| 117 | 00:13:40,040 - 00:13:46,040 | so for instance, something in English, and I wanted to let's say German question answering. So | 比如将英文文本翻译为德文，或进行德语问答任务。 |
| 118 | 00:13:46,040 - 00:13:51,400 | typically, you know, the chat GPT, Gemini that you're using, you know, the system. So you ask a | 通常，您所使用的 ChatGPT、Gemini 等系统，您知道的，就是这类系统。 |
| 119 | 00:13:51,400 - 00:13:58,360 | question and you have a response. And then you have like other tasks as well, like summarization, | 您提出一个问题，然后获得一个回答。此外，您还有其他任务，例如摘要生成， |
| 120 | 00:13:58,360 - 00:14:03,800 | you want to summarize an article, let's say, or just generate something. So something can be | 比如说，您想对一篇文章进行摘要，或者仅需生成某些内容。因此，这类任务可以是 |
| 121 | 00:14:03,800 - 00:14:12,840 | generate codes, generate a poem, can also be a lot of things. Cool. So now what we will do | 生成代码、创作诗歌，还可以做很多事情。很酷。那么接下来我们要做的 |
| 122 | 00:14:13,720 - 00:14:21,000 | is go through these tasks one by one to just illustrate what people typically handle with. | 是逐一介绍这些任务，以说明人们通常如何处理它们。 |
| 123 | 00:14:21,720 - 00:14:27,080 | So we're going to start with the first bucket, which is the classification bucket. | 因此，我们将从第一个类别开始，即分类任务。 |
| 124 | 00:14:27,800 - 00:14:31,640 | And here we're going to illustrate this with the sentiment extraction task. | 接下来，我们将以情感抽取任务为例来说明这一点。 |
| 125 | 00:14:32,520 - 00:14:39,160 | So let's suppose we have a sentence, this teddy bear is so cute, we want our model to predict, | 假设我们有一个句子：“这只泰迪熊太可爱了”，我们希望模型能预测出， |
| 126 | 00:14:39,160 - 00:14:45,320 | you know, this to be a positive sentiment. But typically what you would use is, you know, | 您知道，该句表达的是正面情感。但通常情况下，您会使用的是，您知道， |
| 127 | 00:14:45,320 - 00:14:51,080 | datasets that are around sentiment extraction datasets. So I mentioned movie reviews. So this is | 与情感抽取相关的数据集。因此，我提到了电影评论。这就是 |
| 128 | 00:14:51,080 - 00:14:57,960 | IMDB critics, but you also have reviews about products, Amazon reviews, or, you know, tweets. | IMDB影评，但你还可以获得产品评论，例如亚马逊评论，或者你知道的推文。 |
| 129 | 00:14:58,600 - 00:15:07,960 | Now I guess it's called X. So X posts. And the way you would evaluate such outputs would be by | 现在我猜它已更名为X。因此是X平台上的帖子。而评估此类输出的方法则是通过 |
| 130 | 00:15:07,960 - 00:15:16,200 | typically using traditional classification metrics. So you have accuracy, which is, you know, how many | 通常采用传统的分类评估指标。例如准确率（accuracy），即你所知道的—— |
| 131 | 00:15:16,280 - 00:15:19,640 | what is the percentage of the observations that you correctly predicted. | 你正确预测的观测样本所占的百分比。 |
| 132 | 00:15:21,160 - 00:15:27,080 | But you also have two key metrics, which I'm just going to remind, I'm not sure if everyone knows | 但还有两个关键指标，我仅作简要回顾，不确定是否所有人都了解 |
| 133 | 00:15:27,080 - 00:15:33,720 | about them. So one is precision, which is out of all the positive predictions that you made, | 关于它们。其中第一个指标是精确率（Precision），即你在所有预测为正类的样本中，有多少预测是正确的。 |
| 134 | 00:15:34,360 - 00:15:42,680 | which ones were correct. And then the second one is recall. Out of all the true labels, | 第二个指标是召回率（Recall），即在所有真实标签为正类的样本中， |
| 135 | 00:15:43,640 - 00:15:49,640 | how many of them did you correctly predict as being positive? And you have this metric called | 你正确预测为正类的样本占多少比例？此外，还有一个名为 |
| 136 | 00:15:49,640 - 00:15:55,880 | the F1 score, which basically takes the harmonic mean of precision and recall to just give you one | F1分数，它本质上是精确率和召回率的调和平均值，从而为你提供一个单一数值。 |
| 137 | 00:15:55,880 - 00:16:02,840 | number. So now you may wonder, you know, why do you need all these metrics? So the short answer | 因此，你现在可能会疑惑：为什么需要这么多评估指标？简短的回答是， |
| 138 | 00:16:02,840 - 00:16:11,400 | is that sometimes you have tasks and datasets where your classes are very in balance. So for instance, | 有时你的任务和数据集中各类别样本数量极不平衡。例如， |
| 139 | 00:16:11,400 - 00:16:18,760 | you can have 99% of your dataset that is positive label, and then only 1% of the dataset, which is | 你的数据集中可能有99%的样本属于正类标签，而仅有1%的样本属于 |
| 140 | 00:16:18,760 - 00:16:26,600 | negative. And so here, if you take like a metric like accuracy, it can be very misleading. Because | 负类。因此，在这种情况下，若采用准确率（accuracy）这类指标，可能会产生严重误导。因为 |
| 141 | 00:16:26,600 - 00:16:33,640 | if you have a model that would predict everything as the majority class, then you would have a great | 如果你构建一个模型，始终将所有样本预测为多数类，那么该模型的准确率会非常高 |
| 142 | 00:16:33,640 - 00:16:38,520 | classifier, but it's not the case. So that's why precision and recall really play a role. | 分类器，但实际情况并非如此。因此，精确率和召回率才真正发挥作用。 |
| 143 | 00:16:38,760 - 00:16:48,280 | So that's what the first one. Okay, so now let's move to the second category of NLP tasks. So this | 这就是第一类任务。好的，现在我们进入自然语言处理任务的第二类。即 |
| 144 | 00:16:48,280 - 00:16:55,080 | one is the multi classification category. So you have an input text, and you predict multiple things. | 多分类任务。在此类任务中，你输入一段文本，并预测多个结果。 |
| 145 | 00:16:55,960 - 00:17:04,040 | And we're illustrating this with the NER task, which as I mentioned, is about identifying the | 我们以命名实体识别（NER）任务为例来说明这一点，如前所述，该任务旨在识别给定词语的类别。 |
| 146 | 00:17:04,040 - 00:17:11,640 | category of given words. And so here, for instance, we want to identify teddy bear as being an entity. | 因此，例如在此处，我们希望将“teddy bear”（泰迪熊）识别为一个实体。 |
| 147 | 00:17:13,000 - 00:17:21,320 | I guess for that, you would use classification metrics, but not at the sentence level, but more | 我想为此应采用分类评估指标，但并非在句子层面，而是更侧重于…… |
| 148 | 00:17:21,320 - 00:17:28,920 | either at the token level or at the entity type level. And by that, I mean, let's suppose you | 无论是在词元（token）层面，还是在实体类型（entity type）层面。具体而言，我的意思是：假设你有一个类别，比如“地点”（location），而你想了解模型在该类别中对词语的预测效果如何。 |
| 149 | 00:17:28,920 - 00:17:36,760 | have a category, let's say location, and you want to know how well you're predicting words in that | 那么，你通常会将这些评估指标按该类别进行聚合。 |
| 150 | 00:17:36,760 - 00:17:44,680 | category. So you would typically aggregate these metrics as a function of that. Cool. | 好的。 |
| 151 | 00:17:47,560 - 00:17:52,520 | Okay, let's go to the last category, which is, as I mentioned, the most popular one. So this one is | 好的，我们来看最后一个类别，也就是我之前提到的最受欢迎的类别。 |
| 152 | 00:17:53,400 - 00:18:01,240 | text in, text out. So I'm illustrating this with the machine translation task, which is around | 文本输入，文本输出。我以机器翻译任务为例来说明这一点，该任务涉及 |
| 153 | 00:18:02,040 - 00:18:08,760 | translating a text from a source language to a target language. So here you have the example with | 将文本从源语言翻译成目标语言。此处展示了一个示例，其中包含 |
| 154 | 00:18:08,760 - 00:18:16,520 | English to French. So cute teddy bear is reading, nooghsant peluche mignon li. So for that, I guess | 英语到法语。如此可爱的泰迪熊正在阅读，一只可爱的毛绒玩具正在读书。 |
| 155 | 00:18:16,520 - 00:18:25,080 | it's harder to get data sets because here you need to have pairs of text. So you have a very popular | 因此，获取数据集难度更大，因为此处需要成对的文本。 |
| 156 | 00:18:25,080 - 00:18:32,760 | data set that's called WMT, which stands for workshop on machine translation. And that one | 有一个非常流行的数据集名为WMT，即“机器翻译研讨会”。而该数据集 |
| 157 | 00:18:32,760 - 00:18:39,720 | contains a bunch of paired sequences in different languages. So for instance, you have the English, | 包含大量不同语言的成对语句序列。例如，其中包含英语、法语、英语、德语等语句，这些数据源自欧洲议会数据集。 |
| 158 | 00:18:39,720 - 00:18:44,280 | French, English, German coming from the European Parliament data set, for instance. | 例如，这些语句来自欧洲议会数据集，包括英语、法语、英语和德语。 |
| 159 | 00:18:45,000 - 00:18:52,280 | Okay, so to evaluate those, to evaluate the performance of your model, it's actually a lot more | 好的，因此要评估这些模型——即评估您模型的性能——实际上要复杂得多。 |
| 160 | 00:18:52,280 - 00:19:00,680 | tricky because as you can imagine, you can have many different ways to translate something. I'm sure | 这很棘手，因为正如你所能想象的，翻译某段内容可能有多种不同的方式。我确信 |
| 161 | 00:19:00,680 - 00:19:09,080 | many of us in the room are bilingual, trial and trailing. So yeah, that's what is making this | 在座的许多人都是双语者，且具备试译和校对经验。因此，没错，正是这一点让这项工作 |
| 162 | 00:19:09,800 - 00:19:19,960 | hard. So in the past, people have used several rule based metrics to do that. So one that you may | 变得困难。过去，人们曾采用若干基于规则的指标来完成这项任务。其中一种你可能 |
| 163 | 00:19:19,960 - 00:19:30,840 | have heard is blue. Blue stands for bilingual evaluation under study. And it is a measure of how | 听说过的是BLEU。BLEU代表“双语评估替补”（Bilingual Evaluation Understudy）。 |
| 164 | 00:19:30,840 - 00:19:39,560 | well your translation stands with respect to a reference text. Same story for rouge, which is | 它用于衡量你的译文与参考文本之间的匹配程度。 |
| 165 | 00:19:39,560 - 00:19:47,000 | actually a suite of metrics, but captures that in a different way. And you will see that the | ROUGE的情况类似，它实际上是一组指标，但以不同方式体现这一评估目标。 |
| 166 | 00:19:47,000 - 00:19:52,520 | machine learning community is funny because blue, I'm not sure if you know, French means blue, but | 机器学习社区很有趣，因为“blue”（蓝色）——我不确定你是否知道，“法语”中“bleu”意为“蓝色”，但 |
| 167 | 00:19:52,600 - 00:20:02,520 | rouge means red. So yes, they try to kind of add some fun in this. But the problem with these metrics | “rouge”意为“红色”。因此，他们确实在其中加入了一些趣味性。但这些评估指标的问题在于， |
| 168 | 00:20:02,520 - 00:20:11,400 | is that you always need a reference text. So you basically need labels. And in practice, | 你始终需要一个参考文本，也就是说，你基本上需要标注数据。而在实际应用中， |
| 169 | 00:20:11,400 - 00:20:20,920 | having labels is very cost expensive. It takes a lot of time, a lot of money to get labels. | 获取标注数据成本非常高昂，需要耗费大量时间与资金。 |
| 170 | 00:20:21,640 - 00:20:27,240 | And we will see later in the class that with the progress that we have made in the LLM space, | 我们将在本课程后续内容中看到，随着我们在大语言模型（LLM）领域取得的进展， |
| 171 | 00:20:27,240 - 00:20:34,920 | or that the community has made in the LLM space, we can actually forego of these reference based | 或者整个社区在大语言模型（LLM）领域取得的进展，我们实际上可以摒弃这些基于参考标准的方法。 |
| 172 | 00:20:34,920 - 00:20:41,560 | metrics and go towards a more reference free kind of metrics. And we will see that later on. | 评估指标，并转向更少依赖参考文本的指标类型。我们稍后会看到这一点。 |
| 173 | 00:20:43,480 - 00:20:47,240 | And then the last metric that I will say that people sometimes use is called | 然后，我要介绍的最后一个有时被人们使用的指标称为 |
| 174 | 00:20:47,320 - 00:20:53,880 | Proplexity. And Proplexity only looks at the probabilities that are out to buy the model. | 困惑度（Perplexity）。而困惑度仅考察模型输出的概率值。 |
| 175 | 00:20:54,440 - 00:21:00,760 | And it basically quantifies how surprised the model is by its output. | 它本质上是对模型对其自身输出感到意外程度的量化。 |
| 176 | 00:21:02,920 - 00:21:07,560 | So blue and rouge, the higher the better, the complexity, the lower the better. | 因此，蓝色与ROUGE指标越高越好，而复杂度则越低越好。 |
| 177 | 00:21:08,120 - 00:21:21,960 | And I guess LLMs have been kind of a hot topic since 2022. But actually, the field goes way back, | 我想，大语言模型（LLMs）自2022年起便成为热门话题，但实际上该领域的历史要久远得多。 |
| 178 | 00:21:22,680 - 00:21:31,560 | way before that year. So in the 80s, we'll see it in a second. But there's a class of models that | 远早于那一年。因此，在20世纪80年代，我们稍后便会看到这一点。但当时已存在一类模型， |
| 179 | 00:21:31,560 - 00:21:39,000 | were actually kind of third of, even in the 80s. And the 90s, we had LLMs that we'll see also in | 实际上早在80年代就已占到约三分之一。而到了90年代，我们已有大语言模型（LLMs），稍后也会看到。 |
| 180 | 00:21:39,000 - 00:21:46,360 | a second. But the problem was during that time, we didn't have the internet, we didn't have a lot of | 但当时的问题在于，我们尚未拥有互联网，也没有大量 |
| 181 | 00:21:46,360 - 00:21:52,200 | compute. And I guess this was one of the limiting factors which prevented these models from like | 计算能力。我想这曾是限制此类模型发展的关键因素之一，导致如今这类模型无法被训练出来。 |
| 182 | 00:21:53,240 - 00:22:00,440 | the models from today from being trained. And then more recently, we've had several advances. So | 然后，近期我们取得了若干重要进展。 |
| 183 | 00:22:00,520 - 00:22:09,720 | World2Vec was really one of the kind of pioneering work in just computing meaningful embeddings. | Word2Vec 实际上是早期开创性工作之一，旨在计算具有实际意义的词嵌入。 |
| 184 | 00:22:10,920 - 00:22:16,840 | And we'll see it in a second. And then of course, we had the Transformers, which were part of a | 我们稍后会看到这一点。接着，当然还有Transformer模型，它出自一篇发表于2017年的论文，而该论文基本上构成了当今所见模型的基础。 |
| 185 | 00:22:16,840 - 00:22:23,560 | paper that was published in 2017, which is basically at the foundation of the models that you see today. | 然后这些模型仅通过算力，以及数据规模两方面不断扩展。 |
| 186 | 00:22:23,800 - 00:22:32,520 | And then these models, they just were scaled up both by compute, but also in terms of the data | 接着这些模型仅通过算力，以及数据规模两方面不断扩展。 |
| 187 | 00:22:32,520 - 00:22:39,480 | that was used to train them. And that's how LLMs were dubbed. And I guess these are more like the | 用于训练它们的数据。正因如此，大语言模型（LLMs）才得名。我想这些模型更偏向于2020年代的技术。 |
| 188 | 00:22:39,480 - 00:22:51,240 | 2020s. But yeah, I guess we'll see those. Cool. Any questions on, I guess, the high level? | 但没错，我想我们很快就会见到它们。很好。那么，关于整体概况，大家有什么问题吗？ |
| 189 | 00:22:51,960 - 00:23:03,160 | Cool. Everyone good? Cool. So I guess the first question that I want to ask ourselves is | 很好。大家都没问题吧？很好。那么，我想首先向自己提出的问题是 |
| 190 | 00:23:04,440 - 00:23:11,160 | what we want to do is to have a model that handles text. But models, they understand numbers, they | 我们的目标是构建一个能够处理文本的模型。但模型本身理解的是数字，而非文本。 |
| 191 | 00:23:11,160 - 00:23:18,600 | don't really understand text. So we need to somehow do something with that text to make it more | 它们实际上并不理解文本。因此，我们需要对文本进行某种处理，使其变得更可量化， |
| 192 | 00:23:19,400 - 00:23:26,280 | quantifiable, something that a model can understand. So if you look at a sentence, for instance, | 从而让模型能够理解。例如，我们来看一个句子， |
| 193 | 00:23:26,280 - 00:23:33,160 | a cute teddy bear is reading, you first need to ask yourself, how can you cut | 一只可爱的泰迪熊正在阅读，你首先需要问自己：如何将这句话切分后输入模型？ |
| 194 | 00:23:34,040 - 00:23:43,880 | this sentence to pass it to a model? So this part is called tokenization. And what it entails is | 因此，这一部分被称为“分词”（tokenization）。其含义是 |
| 195 | 00:23:44,440 - 00:23:50,280 | basically cutting the text with respect to some arbitrary unit of text. | 基本上按照某种任意的文本单位对文本进行切分。 |
| 196 | 00:23:52,120 - 00:23:58,040 | So there are several ways of doing this. I guess the first way is doing it completely arbitrarily. | 因此，实现这一点有多种方法。我想第一种方法是完全随意地进行。 |
| 197 | 00:23:58,920 - 00:24:02,680 | So here, for instance, you would have A that would be one unit of text, | 例如，此处的“A”将是一个文本单元， |
| 198 | 00:24:03,640 - 00:24:08,120 | cute would be another unit of text, teddy bear would be another one and so on. | “可爱的”将是另一个文本单元，“泰迪熊”又是一个文本单元，依此类推。 |
| 199 | 00:24:09,080 - 00:24:15,880 | And by the way, the unit of text is called a token, which is why the method is called tokenization. | 顺便提一下，文本的基本单位称为“词元”（token），因此该方法被称为“词元化”（tokenization）。 |
| 200 | 00:24:19,000 - 00:24:21,960 | Another way would be to just separate by words. | 另一种方法是直接按单词进行切分。 |
| 201 | 00:24:25,160 - 00:24:33,800 | But I guess we would have always pros and cons. I guess one of the goals that we want to achieve | 但我想任何方法都各有优劣。我想我们希望实现的目标之一是 |
| 202 | 00:24:33,800 - 00:24:39,240 | is for us to then be able to represent these tokens in a meaningful way. | 目的是让我们能够以一种有意义的方式表示这些标记。 |
| 203 | 00:24:40,120 - 00:24:49,320 | So one con with doing this at the word level is you will end up with words that look similar, | 因此，在词级别上执行此操作的一个缺点是，最终会得到外观相似的词， |
| 204 | 00:24:49,880 - 00:24:56,760 | but that are actually considered as different tokens. And I guess the limitation here is you | 但它们实际上被视为不同的标记。我想此处的局限性在于 |
| 205 | 00:24:56,760 - 00:25:05,080 | will need to compute embeddings for these similar yet different tokens and somehow make | 需要为这些相似但又不同的词元计算嵌入向量，并以某种方式使其嵌入向量彼此接近。 |
| 206 | 00:25:05,080 - 00:25:11,320 | their embeddings similar. So I'll give you an example. So let's suppose I have the word bear | 因此，我将为你举一个例子。假设我有单词“bear”（熊）， |
| 207 | 00:25:12,600 - 00:25:20,360 | and then you have another word plural form bears. So these two words, they are very similar. Just | 然后你还有另一个单词，即其复数形式“bears”（熊们）。这两个单词非常相似。仅 |
| 208 | 00:25:20,360 - 00:25:26,360 | one is singular, the other one is plural. If we go ahead with the word level tokenization, | 一个是单数，另一个是复数。如果我们继续采用词级别分词， |
| 209 | 00:25:27,400 - 00:25:33,960 | then we will end up with just two different entities, which are basically just considered | 那么最终只会得到两个不同的实体，而它们本质上仅被视为 |
| 210 | 00:25:33,960 - 00:25:43,480 | as different. Same with run and then runs, you know, variations of verbs. So for that reason, | 彼此不同。同样地，“run”和“runs”也是如此，即动词的不同形式。因此， |
| 211 | 00:25:43,720 - 00:25:54,680 | people have dug into a category of tokenizers that are called subword tokenizers, | 人们深入研究了一类称为子词分词器（subword tokenizers）的分词器， |
| 212 | 00:25:55,400 - 00:26:03,640 | which is around leveraging roots of words in order to find where the common roots that we | 其核心思路是利用单词的词根，以识别这些单词中共同存在的词根。 |
| 213 | 00:26:03,640 - 00:26:09,000 | can find is in these words. For instance, for bear and bears, you would have the bear particle that | 例如，在“bear”和“bears”中，你都会得到“bear”这一词干部分。 |
| 214 | 00:26:09,000 - 00:26:18,200 | would be kind of shared. And so I guess the pro is that you get to leverage the root of the words, | 将在一定程度上共享。因此，我认为其优势在于你能利用单词的词根， |
| 215 | 00:26:18,920 - 00:26:27,720 | but then the con here is that your sequence would be longer. And we will see why this is a con. | 但此处的缺点是，你的序列长度会变长。我们随后将看到为何这是个缺点。 |
| 216 | 00:26:28,920 - 00:26:35,960 | I guess later on, I guess I can give you a preview. So the complexity of these models | 我想稍后可以为你提前透露一下：这些模型的复杂度 |
| 217 | 00:26:36,760 - 00:26:43,720 | is also a function of the sequence length. So the more tokens you have to process, | 也取决于序列长度。因此，需要处理的词元（tokens）越多， |
| 218 | 00:26:44,600 - 00:26:50,520 | the more time it would take for your model to run, because it needs to basically process all these | 模型运行所需的时间就越长，因为它本质上需要处理所有这些 |
| 219 | 00:26:50,520 - 00:27:00,360 | tokens. So that's one con. So pro is it leverages the root of words. Con is it just makes your | 词元。这就是一个缺点。优点在于它利用了单词的词根；缺点则在于它只会使你的 |
| 220 | 00:27:01,320 - 00:27:09,560 | sequences longer. Okay, you have a last category of ways of tokenizing things, | 序列更长。好的，您还有最后一类分词方法， |
| 221 | 00:27:09,560 - 00:27:14,440 | which is just going at the character level, just like taking all characters. So here, | 即直接按字符级别进行分词，也就是将所有字符逐一拆分。因此，在此处， |
| 222 | 00:27:16,360 - 00:27:23,480 | I guess you and I, when you write a message, we typically have sometimes misspellings. | 我想，您和我平时发送消息时，有时会出现拼写错误。 |
| 223 | 00:27:24,360 - 00:27:34,440 | And with the sub word way of tokenizing things, you may not be able to recognize the word that has | 而采用子词（subword）方式进行分词时，你可能无法识别出拼写错误的单词。 |
| 224 | 00:27:34,440 - 00:27:41,400 | been misspelled. And this is something that the character level tokenizer can, I guess, | 而字符级（character-level）分词器则可以——我想——对此加以考虑。 |
| 225 | 00:27:41,400 - 00:27:47,640 | take into consideration. But here, the problem is you have a sequence length that's much, much | 但此处的问题在于，序列长度会变得长得多、多得多。 |
| 226 | 00:27:47,640 - 00:27:53,480 | longer, which will make your model, I guess, take much more time to process the sequence. | 更长，这会使你的模型处理该序列所需的时间大大增加。 |
| 227 | 00:27:54,200 - 00:28:01,080 | So that's one con. And then the other con is, I guess, when you want to represent each of these | 因此，这是第一个缺点。另一个缺点则是，当你试图表示这些标记中的每一个时， |
| 228 | 00:28:01,080 - 00:28:07,880 | tokens, I guess, it's very hard to know what a representation of a letter really means. | 我想，很难确切理解单个字母的表征究竟意味着什么。 |
| 229 | 00:28:08,840 - 00:28:15,000 | Like, what does the representation of the letter you mean? Very hard. | 比如，你所说的字母的表征到底指什么？非常难。 |
| 230 | 00:28:17,960 - 00:28:26,280 | Cool. So I have just a quick recap. So word level is a super naive way, super simple way of, | 很好。我来快速小结一下。词级别是一种极其朴素、极其简单的方法， |
| 231 | 00:28:27,480 - 00:28:34,600 | I guess, dividing your text into arbitrary units. But then the problem is, as we mentioned, | 我想，就是将文本随意切分为若干单元。但问题在于，正如我们之前提到的， |
| 232 | 00:28:34,600 - 00:28:40,840 | we do not leverage the root of words. And I did not mention this, but there's a term. | 我们并不利用词根。 |
| 233 | 00:28:41,480 - 00:28:49,960 | Whenever you cut something, and then at inference time, when you want to make a prediction, | 每当你对某物进行切分，然后在推理阶段需要做出预测时， |
| 234 | 00:28:49,960 - 00:28:56,120 | I guess one prerequisite that you have is that you need to have the token | 我想你有一个前提条件，即你需要拥有该词元。 |
| 235 | 00:28:56,840 - 00:29:00,440 | that you saw at training time. You need to have it in your training sets. | 你在训练期间所见到的词。你的训练集必须包含这些词。 |
| 236 | 00:29:02,040 - 00:29:09,480 | And the problem is, let's suppose at inference time, you cut your text into words. And let's | 问题在于，假设在推理阶段，你将文本切分为单词。而 |
| 237 | 00:29:09,480 - 00:29:14,840 | suppose you have not seen a word at training time, you will need to mark it as unknown. | 假设某个单词在训练期间未曾出现过，你就需要将其标记为“未知”。 |
| 238 | 00:29:16,600 - 00:29:19,240 | And so this thing is called OOV out of vocabulary. | 因此，这一现象被称为“OOV”（词汇表外词）。 |
| 239 | 00:29:21,240 - 00:29:27,080 | So luckily, the subword level tokenizer mitigates that problem. So you have | 幸运的是，子词级分词器能在一定程度上缓解该问题。因此，你面临 |
| 240 | 00:29:28,040 - 00:29:35,400 | like a lower risk of OOV, but still you can have. And as we mentioned in terms of the pro, | OOV 的风险较低，但仍有可能发生。而正如我们之前在优势方面所提到的， |
| 241 | 00:29:36,360 - 00:29:46,360 | you leverage the root of the words. And then character level is robust to our misspellings | 你利用词语的词根。而字符级处理则对我们的拼写错误具有鲁棒性。 |
| 242 | 00:29:46,360 - 00:29:53,880 | and our casing errors. But the problem is, it makes computations just much slower. And your | 同时也对大小写错误具有鲁棒性。但问题在于，这会使计算速度显著变慢。而且你的 |
| 243 | 00:29:53,880 - 00:30:01,080 | sequences would be very, very long, which will also make your inference time much higher. | 序列会变得非常、非常长，这也会大幅增加推理时间。 |
| 244 | 00:30:01,080 - 00:30:08,200 | That sounds good. I guess this is really the foundation of how to handle things with text. | 这听起来不错。我想这确实是处理文本相关事务的基础方法。 |
| 245 | 00:30:08,200 - 00:30:18,360 | But yeah, it doesn't make sense overall. Cool. Okay. So now, okay, what we did is we took | 但没错，整体来看这并不合理。很好。好的。那么现在，好的，我们所做的就是 |
| 246 | 00:30:19,240 - 00:30:25,720 | an input text. What we did is we cut it into parts that are basically tokens. | 输入一段文本。我们所做的是将其切分为若干部分，这些部分本质上就是词元（tokens）。 |
| 247 | 00:30:26,680 - 00:30:33,080 | So in order for our model to understand these tokens, we need to find a representation for | 因此，为了让我们的模型理解这些词元（tokens），我们需要为它们各自找到一种表示形式。 |
| 248 | 00:30:33,080 - 00:30:39,320 | each of them. So here we're going to take a look at this. So that's called word representation or | 因此，接下来我们将重点考察这一问题。这种表示方式被称为词表示（word representation），或更准确地说， |
| 249 | 00:30:39,320 - 00:30:47,960 | more, I guess, more correct way it should be token representation. So we want to find a way to | 应称为词元表示（token representation）。我们的目标是找到一种方法来 |
| 250 | 00:30:48,040 - 00:30:56,680 | represent each of these tokens. So the simple and naive way to do this would be to just assign | 表示这些词元中的每一个。因此，实现这一目标最简单、最直接的方法就是为每个单词或每个词元分配一个独热向量。 |
| 251 | 00:30:57,400 - 00:31:07,320 | a one hot vector for each word or for each token. So for instance, let's suppose we have a vocabulary | 例如，假设我们的词表包含三个词元：book（书）、soft（柔软）和 teddy bears（泰迪熊）。 |
| 252 | 00:31:07,320 - 00:31:16,120 | of three tokens, book, soft and teddy bears. We would have, let's say, soft, that is a 100 vector | 我们将拥有，比如说，“soft”对应一个[1, 0, 0]向量。 |
| 253 | 00:31:16,840 - 00:31:23,960 | teddy bear that is, let's say, a 010 vector and book that is, let's say, a 001 vector. | 泰迪熊，比如说，是一个010向量；而书，比如说，是一个001向量。 |
| 254 | 00:31:25,320 - 00:31:35,400 | So this is called a one hot encoding OHE, we typically see. So cool. Yeah, this is a way | 这种表示法被称为“独热编码”（OHE），是我们通常所见的形式。太酷了！没错，这是一种 |
| 255 | 00:31:35,400 - 00:31:43,480 | to represent our tokens. But basically what people want to do is compare these tokens to | 表示我们词元的方法。但人们真正想做的，其实是将这些词元相互进行比较。 |
| 256 | 00:31:43,480 - 00:31:52,280 | basically see which ones are more similar to what other ones. So common similarity measure that | 基本上就是观察哪些向量彼此之间更为相似。因此，人们常用的一种相似度度量方法叫做余弦相似度。 |
| 257 | 00:31:52,280 - 00:32:00,360 | people use is something called cosine similarity. I'm not sure if you have heard of it. So we can | 我不确定你是否听说过这个概念。我们可以将其理解为：观察这些向量在n维空间中所形成的夹角。 |
| 258 | 00:32:00,360 - 00:32:09,480 | think of it as just seeing what angle these vectors make in the n dimensional space. And | 并 |
| 259 | 00:32:10,360 - 00:32:15,960 | if, I guess they are pointing in the right, in the same direction, then maybe they're similar, | 如果，我想它们指向相同的方向，那么它们可能相似； |
| 260 | 00:32:15,960 - 00:32:21,960 | maybe if they're orthogonal, maybe they're kind of independent. And if they're completely opposite, | 如果它们相互正交，那么它们可能在某种程度上彼此独立；如果它们完全相反， |
| 261 | 00:32:21,960 - 00:32:29,400 | then maybe they're opposite. That's basically the mental model we want to go into. So the problem is | 那么它们可能互为对立。这基本上就是我们希望采用的思维模型。因此，问题在于 |
| 262 | 00:32:30,600 - 00:32:37,080 | if you represent your tokens in a one hot fashion, you will end up with all your vectors | 如果你以独热（one-hot）方式表示词元，那么最终所有向量将彼此正交。 |
| 263 | 00:32:37,720 - 00:32:47,720 | being orthogonal to one another. So that's the problem. So ideally what we want is for tokens | 这就是问题所在。因此，理想情况下，我们希望语义相同或相近的词元之间具有较高的相似度。 |
| 264 | 00:32:47,720 - 00:32:57,480 | that mean the same or similar to basically have a high similarity. And for tokens that are not | 而语义不相关的词元之间则应具有较低的相似度。 |
| 265 | 00:32:57,480 - 00:33:05,160 | similar, like on, like about different things to be more like orthogonal. So here I just, | 类似地，就像……关于不同事物，使其彼此更趋于正交。因此，此处我仅出于图示目的， |
| 266 | 00:33:05,160 - 00:33:11,800 | for illustrative purposes, teddy bears are soft. So you want teddy bear and soft to be, | 以泰迪熊为例：泰迪熊是柔软的。因此，你希望“泰迪熊”与“柔软”之间具备， |
| 267 | 00:33:12,360 - 00:33:17,240 | I guess, with a high similarity. And let's say teddy bear and book, which is kind of independent, | 我想，较高的相似度；而假设“泰迪熊”与“书”之间则基本相互独立， |
| 268 | 00:33:17,240 - 00:33:23,960 | you want them to be closer to zero. So that's what you want. That's what you have with one | 你希望它们更接近零。因此，这就是你的目标。使用独热编码（one-hot encoding）时，你就能达到这一目标。 |
| 269 | 00:33:23,960 - 00:33:41,000 | hot encoding. And that's what you want. Yeah. Sorry. Oh, I see. The question is why do you | 这就是你的目标。是的。抱歉。哦，我明白了。问题是：你为什么在意范数（norm）？ |
| 270 | 00:33:41,000 - 00:33:52,520 | care about the norm? So I guess cosine similarity is actually normalized by norms. So it's that | 所以，我想余弦相似度（cosine similarity）实际上就是通过范数进行归一化的。正是如此。 |
| 271 | 00:33:52,520 - 00:33:56,280 | product. Oh, you mean why did I just put that product here instead of two? | 乘积。哦，你的意思是，我为什么刚才把那个乘积放在这里，而不是放两个？ |
| 272 | 00:34:01,160 - 00:34:04,280 | Oh, I see. And your question is why do we not care about the norm? | 哦，我明白了。你的问题是：我们为何不关心范数？ |
| 273 | 00:34:06,120 - 00:34:11,240 | Cool. I guess the viewers know the question. I guess these measures, they're all, you know, | 很好。我想观众已经明白这个问题了。我想这些度量方式，它们全都是……你知道的， |
| 274 | 00:34:11,240 - 00:34:18,440 | measures. There are all ways to try to capture these kind of similarity things. | 度量方法。人们提出了各种方法来尝试捕捉这类相似性。 |
| 275 | 00:34:19,080 - 00:34:27,560 | So I guess why do you not care about the norm? I guess it's how people have tried to kind of | 所以我想，你为何不关注范数呢？我想这正是人们尝试量化该问题的方式。 |
| 276 | 00:34:27,560 - 00:34:35,320 | quantify that. I guess you will need to see how your vectors are trained and whether the norm | 我想你需要考察你的向量是如何训练的，以及范数是否具有意义。 |
| 277 | 00:34:35,320 - 00:34:42,760 | would be indicative of something. I guess the best answer I can give you is, I guess this is a measure. | 将表明某种情况。我想我能给出的最佳答案是，这大概是一种衡量方式。 |
| 278 | 00:34:42,760 - 00:34:49,800 | This is not the perfect measure. Yeah. People may use also that product as a measure. But yeah, | 这并非一种完美的衡量方式。是的。人们也可能将该产品用作一种衡量标准。但确实如此， |
| 279 | 00:34:49,800 - 00:34:56,280 | I don't have like a great answer for you. Cool. But as long as you capture, I guess, how these | 我并没有一个特别出色的答案提供给您。好的。但只要您能捕捉到——我想——这些 |
| 280 | 00:34:56,280 - 00:35:02,600 | vectors, they're pointing, I guess typically what you care about is the angle between them. | 向量，它们具有方向性；通常而言，你关注的往往是它们之间的夹角。 |
| 281 | 00:35:03,800 - 00:35:07,240 | But yeah, typically you don't really take into consideration the norm. | 没错，通常你并不会真正考虑其模长（范数）。 |
| 282 | 00:35:07,240 - 00:35:13,960 | Cool. Any questions? Any other questions? Yep. | 很好。大家有问题吗？还有其他问题吗？是的。 |
| 283 | 00:35:21,880 - 00:35:22,360 | Yep. | 是的。 |
| 284 | 00:35:27,080 - 00:35:27,580 | Yep. | 是的。 |
| 285 | 00:35:29,000 - 00:35:29,480 | Yep. | 是的。 |
| 286 | 00:35:38,200 - 00:35:44,920 | It's a great question. So question is around size of vocabulary and how that would inform the | 这是个非常好的问题。问题主要围绕词汇量的大小，以及该大小如何影响对词（word）、子词（subword）等单元的选择，并且这种影响在不同语言间有何差异。 |
| 287 | 00:35:44,920 - 00:35:49,720 | choice respect to word, subword, and how that changes across languages. It's a great question. | 这是个非常好的问题。问题聚焦于词汇规模，以及该规模如何指导我们在词、子词层面做出选择；同时，这种指导方式会因语言而异。 |
| 288 | 00:35:50,520 - 00:35:55,160 | So I would say it really depends, first of all, on the tasks that you're trying to achieve. If your | 因此，我想说，这首先确实取决于您试图完成的具体任务。如果您的 |
| 289 | 00:35:55,160 - 00:36:01,320 | task is just about one language, you will just take that same language. You typically go with a | 任务仅涉及一种语言，因此你只需使用该语言本身。 |
| 290 | 00:36:01,320 - 00:36:09,560 | subword tokenizer just because of the reasons that we mentioned here. So I guess subwords is | 通常你会选择子词（subword）分词器，原因正是我们此处所提到的。 |
| 291 | 00:36:09,560 - 00:36:17,400 | a nice tradeoff between being able to identify words by their roots, like leveraging that, | 因此，子词分词是一种不错的折中方案，既能通过词根识别单词，又能充分利用这一特性。 |
| 292 | 00:36:17,400 - 00:36:28,360 | but also running less into the OOV risk. So in terms of the size, I know that people, they've, | 同时也更少遭遇未登录词（OOV）风险。因此，就词表规模而言，我知道研究人员曾 |
| 293 | 00:36:29,320 - 00:36:34,840 | you know, like tried different things. I think typically for English, you would target something | 尝试过各种不同方案。我认为，对于英语而言，词表规模通常设定在数万量级。 |
| 294 | 00:36:34,840 - 00:36:42,360 | on the order of tens of thousands of vocabulary size. But you know, like nowadays, the models, | 但如今，各类模型的词表设计已有所不同。 |
| 295 | 00:36:43,320 - 00:36:48,440 | they're a multilingual, they're also about codes. So you will see that the vocabulary size now is | 它们是多语言的，同时也涉及编码。因此，您会发现当前词汇量 |
| 296 | 00:36:48,440 - 00:36:55,480 | sometimes on the order of hundreds of thousands. Okay, so with respect to Chinese, so I guess you | 有时高达数十万级别。好的，就中文而言，我想您 |
| 297 | 00:36:55,560 - 00:37:02,760 | have this, you know, difference in characters that you're using. So for Latin, I guess it's the alphabet | 面临的是所用字符的差异。而对于拉丁语系，我想就是字母表 |
| 298 | 00:37:02,760 - 00:37:08,680 | we're all accustomed to, but of course, for the other ones, you'd have something similar, but in, | 我们早已习以为常，但当然，对于其他语言，情况也类似，只是需采用 |
| 299 | 00:37:08,680 - 00:37:17,720 | I guess, the target language character. So yeah, I would say order of magnitude, tens of thousands | 我想，目标语言的字符。因此，是的，我估计数量级为数万 |
| 300 | 00:37:17,720 - 00:37:23,560 | for one language, hundreds of thousands if it's like multilingual. Yeah, these are the order of | 一种语言，若为多语种，则达数十万。是的，这些就是大致的数量级。 |
| 301 | 00:37:23,560 - 00:37:42,840 | magnitude that you want to target for. Cool, yeah. Great question. So a question is how do you get | 你希望达到的数值量级。很好，是的。非常棒的问题。那么问题来了：你如何获取 |
| 302 | 00:37:42,840 - 00:37:46,520 | those embeddings? So it's actually the next slide. So we're going to talk about this. | 这些嵌入向量？实际上，这正是下一张幻灯片的内容。我们接下来将讨论这一点。 |
| 303 | 00:37:46,840 - 00:38:00,440 | Great. So, okay, so now that we know that the one hot encoding is not a good way to represent tokens, | 很好。那么，好的，现在我们已知独热编码（one-hot encoding）并非表示词元（tokens）的理想方式， |
| 304 | 00:38:00,440 - 00:38:08,120 | what we want to do is to learn those embeddings from the data. So I mentioned that there was this, | 我们希望做的是从数据中学习这些嵌入表示。因此，我之前提到过， |
| 305 | 00:38:09,240 - 00:38:14,920 | you know, paper that came out in the 2010s, so I think it was 2013, that was called word to | 你知道，在2010年代曾发表过一篇论文，我认为是2013年发表的，名为《Word2Vec》。 |
| 306 | 00:38:14,920 - 00:38:24,120 | vex. And the reason why it was so popular is because they showed a very intuitive and interpretable | 它之所以如此流行，是因为该研究展示了一种非常直观且可解释的方法。 |
| 307 | 00:38:24,760 - 00:38:30,200 | way of seeing these embeddings, because they were saying something like, okay, king is the queen, | 理解这些词嵌入的一种方式，因为人们曾这样表述：例如，“国王”之于“女王”， |
| 308 | 00:38:30,200 - 00:38:35,160 | what this is to that, like Paris is to France, what Berlin is to Germany. So there was basically a way | 就如同“巴黎”之于“法国”，“柏林”之于“德国”。因此，本质上存在一种方法， |
| 309 | 00:38:35,880 - 00:38:41,640 | to make sense of the embeddings. So now the question is how did they do that? | 能够对这些词嵌入做出合理解释。那么现在的问题是：他们是如何做到这一点的？ |
| 310 | 00:38:41,960 - 00:38:50,920 | So they had two ways of computing these embeddings. So one way was called continuous bag of words, | 因此，他们有两种计算这些嵌入向量的方法。其中一种方法称为连续词袋（continuous bag of words）， |
| 311 | 00:38:50,920 - 00:38:58,840 | the other one was called skipgram, but they all rely on the same idea, which is let's just leverage | 另一种称为跳元模型（skipgram），但二者均基于同一核心思想：即充分利用我们已有的文本， |
| 312 | 00:38:59,880 - 00:39:07,800 | text that we have and then try to predict something that is part of the text based on, | 然后尝试根据文本中的部分内容来预测文本中另一部分的内容。 |
| 313 | 00:39:07,800 - 00:39:16,760 | let's say, the context. So for instance, continuous bag of words, the goal is you take into consideration | 以“上下文”为例。例如，在连续词袋（CBOW）模型中，目标是综合考虑 |
| 314 | 00:39:16,760 - 00:39:23,560 | the words that are around a given target words, and your goal is to predict that target words. | 某个目标词周围的词语，并以此预测该目标词。 |
| 315 | 00:39:25,400 - 00:39:32,120 | And skipgram is kind of the opposite, you go from a target word and you want to predict | 而Skip-gram模型则恰恰相反：你从一个目标词出发，旨在预测其周围词语。 |
| 316 | 00:39:32,120 - 00:39:38,760 | the words that are around it. So I guess this task is commonly called a proxy task, | 其周围的词语。因此，我猜这项任务通常被称为代理任务（proxy task）， |
| 317 | 00:39:39,640 - 00:39:47,160 | because at the end of the day, in this exercise, what we care about is not necessarily to predict | 因为归根结底，在这项练习中，我们真正关心的并非一定是预测 |
| 318 | 00:39:47,160 - 00:39:54,280 | the next word or at least not yet. Our goal is to learn a representation of these words that are | 下一个词，至少目前还不是。我们的目标是学习这些词语的表征。 |
| 319 | 00:39:54,280 - 00:40:04,120 | meaningful. And so here, the idea is, if you have a model that somehow knows how to predict, | 富有意义。因此，此处的核心思想是：如果你的模型以某种方式掌握了预测下一个词的能力， |
| 320 | 00:40:04,840 - 00:40:13,640 | let's say, the next word, then it means that your model has some understanding of how language works, | 那么就意味着该模型在一定程度上理解了语言的运作机制， |
| 321 | 00:40:15,480 - 00:40:21,320 | which is basically what you want. You basically want an embedding that is reflective of, | 而这恰恰正是你所追求的目标。你本质上需要的是一种能准确反映……的嵌入表示， |
| 322 | 00:40:22,280 - 00:40:30,920 | I guess, what language is, which is king and queen or similar, Paris and France, | 我想，所谓“语言”，即“国王与王后”或类似关系，如“巴黎与法国”， |
| 323 | 00:40:30,920 - 00:40:36,200 | like this is the capital. You want to have these associations embedded in the representation. | 也就是说，巴黎是法国的首都。你希望将这类关联嵌入表征之中。 |
| 324 | 00:40:39,720 - 00:40:45,160 | And let's go through a very simple example of what that looks like. | 接下来，我们通过一个非常简单的例子来说明这种表征的具体形式。 |
| 325 | 00:40:45,880 - 00:40:54,280 | So here, in our example, let's suppose that our proxy task is about predicting the next word. | 因此，在我们的示例中，假设我们的代理任务是预测下一个词。 |
| 326 | 00:40:55,400 - 00:41:05,400 | So here, what we take is a very vanilla neural network model, which basically receives a vector | 此处，我们采用一种非常基础的神经网络模型，该模型本质上接收一个大小为 V 的向量， |
| 327 | 00:41:06,360 - 00:41:18,440 | of size V, has some multiplication and a bias term to get like hidden states. And then another set | 经过若干矩阵乘法运算并加上一个偏置项，从而得到隐藏状态；然后再经过另一组运算。 |
| 328 | 00:41:18,440 - 00:41:27,560 | of multiplications to get our final vector. So here, it's basically a very simple neural network. | 通过多次乘法运算得到最终向量。因此，此处本质上是一个非常简单的神经网络。 |
| 329 | 00:41:28,520 - 00:41:36,280 | So the input is of size V. The hidden layer is of size D, which is typically much smaller than | 输入维度为 V，隐藏层维度为 D，而 D 通常远小于词汇表大小。 |
| 330 | 00:41:36,280 - 00:41:40,840 | the vocabulary. So vocabulary is typically like tens of thousands or hundreds of thousands. So D is | 词汇表大小通常为数万或数十万。因此，D 是 |
| 331 | 00:41:40,840 - 00:41:51,400 | typically hundreds, like 768, for instance, is one example of dimension. So it's much, much smaller. | 通常为数百维，例如768维就是一种维度示例。因此，其维度要小得多。 |
| 332 | 00:41:52,360 - 00:41:59,000 | So what we're trying to do is to learn the word representation through this proxy task. | 因此，我们试图通过这一代理任务来学习词的表示。 |
| 333 | 00:41:59,000 - 00:42:09,720 | And what we're going to do is try to consider the words as inputs and predict the next word. | 具体做法是将词语作为输入，并预测下一个词。 |
| 334 | 00:42:12,520 - 00:42:19,640 | So let's go with the first word of the sequence. So by the way, I use token and words interchangeably. | 那么我们从序列的第一个词开始。顺便提一下，我将“token”和“词”视为同义词，可互换使用。 |
| 335 | 00:42:21,480 - 00:42:27,160 | So let's suppose we have the word A, and we want to predict the next word, which is the word Q. | 假设我们有一个词 A，且希望预测下一个词，即词 Q。 |
| 336 | 00:42:29,160 - 00:42:38,360 | So what we do is we take the word A, we take the one hot encoding representation, | 我们的做法是：取词 A，并采用其独热编码（one-hot encoding）表示。 |
| 337 | 00:42:40,360 - 00:42:45,000 | and we pass it through the network. So here, if you're familiar with neural networks, | 然后将其输入网络。因此，如果你熟悉神经网络， |
| 338 | 00:42:45,000 - 00:42:51,000 | so here you have, I guess, a multiplication between, I guess, a matrix and this vector. | 那么此处进行的，我猜，是某个矩阵与该向量之间的乘法运算。 |
| 339 | 00:42:51,000 - 00:42:59,640 | So you have a hidden state representation, which is a vector of size D. So here, let's suppose it's | 因此你得到一个隐藏状态表示，它是一个维度为 D 的向量。此处，我们假设其为 |
| 340 | 00:42:59,640 - 00:43:08,520 | 0.2 and 0.9. So D equal 2. And then you have, I guess, another pass here. And then you get, | 0.2 和 0.9。因此 D 等于 2。接着，我想这里还有另一次前向传播。然后你得到， |
| 341 | 00:43:08,520 - 00:43:16,920 | after your softmax, a set of probabilities, which are around seeing what is the next word. | 经过 softmax 层后的一组概率值，用于估算下一个词是什么。 |
| 342 | 00:43:17,560 - 00:43:27,880 | So in this example, we have a vocabulary of size six. So the first word is predicted with probability | 因此，在本例中，词汇表大小为六。第一个词以某一概率被预测 |
| 343 | 00:43:27,880 - 00:43:34,760 | 0.2, second word 0.4, and then the other words are all 0.1 in this example. | 0.2，第二个词为0.4，而本例中其余所有词均为0.1。 |
| 344 | 00:43:36,440 - 00:43:45,720 | So let's suppose that we want to somehow be able to maximize our prediction to be the second word | 因此，假设我们希望以某种方式最大化预测结果，使其对应词汇表中的第二个词， |
| 345 | 00:43:45,720 - 00:43:55,240 | of the vocabulary, which is the 0.4. So we basically compare the prediction with, I guess, | 即概率值0.4。因此，我们基本上将预测结果与……我猜是……进行比较， |
| 346 | 00:43:55,240 - 00:43:59,640 | 0100, which is the representation of the second word of the vocabulary. | 0100，即词汇表中第二个词的表示形式。 |
| 347 | 00:44:01,880 - 00:44:08,040 | And then we do the backprop, we update the weights. I'm not sure if everyone is familiar with that | 然后我们进行反向传播，并更新权重。我不确定是否所有人都熟悉这一部分， |
| 348 | 00:44:08,040 - 00:44:16,600 | part, but the idea here is once you obtain a prediction, you compute the loss, so typically | 但此处的核心思想是：一旦获得预测结果，就计算损失值，通常情况下 |
| 349 | 00:44:16,600 - 00:44:26,200 | cross entropy, which will determine how far off you are from the true answer. And based on that | 交叉熵，用于衡量你的预测结果与真实答案之间的偏差程度。而基于该偏差， |
| 350 | 00:44:26,200 - 00:44:34,280 | difference, you're going to update the weights in order to make your prediction closer to the truth. | 你将更新权重，从而使预测结果更接近真实值。 |
| 351 | 00:44:34,360 - 00:44:41,000 | So that's what you do. And then you repeat that process and suppose you take the word cute, | 这就是你要执行的操作。随后，你重复这一过程；假设你选取单词“cute”， |
| 352 | 00:44:42,440 - 00:44:46,840 | which as we said is the second word in the vocabulary. So the one hot | 正如我们之前所说，这是词汇表中的第二个词。因此，其独热（one-hot） |
| 353 | 00:44:47,720 - 00:44:58,200 | encoding representation is 0100. So you go through that network, you have a hidden state, | 编码表示为 0100。接着，你将该向量输入网络，得到一个隐藏状态， |
| 354 | 00:44:58,200 - 00:45:03,080 | like the vector is 0.8 and 0.4, you do that again. And what you want to do is to predict | 比如该向量为 0.8 和 0.4，然后再次执行该操作。而你的目标是进行预测 |
| 355 | 00:45:03,640 - 00:45:10,840 | the next token. And here's teddy bear. And so you see now your model in this example | 下一个词元。接着是“泰迪熊”。因此，您现在可以看到，在此示例中，您的模型 |
| 356 | 00:45:11,400 - 00:45:16,200 | is predicting the next word to be kind of like uniform, but you want to somehow | 预测的下一个词大致呈均匀分布，但您希望以某种方式 |
| 357 | 00:45:16,200 - 00:45:22,360 | maximize the probability for teddy bear. So you go back doing this again and again for all the words. | 提高“泰迪熊”的预测概率。因此，您需反复对所有词语执行此操作。 |
| 358 | 00:45:23,320 - 00:45:31,960 | And at the end of the day, you obtain a model that learns how to predict the next words, | 而最终，你将获得一个能够学习预测下一个词的模型， |
| 359 | 00:45:32,520 - 00:45:38,520 | which is basically the proxy task. And what you're going to do is to take the representation | 这本质上就是代理任务。接下来，你将提取该模型所学到的表征， |
| 360 | 00:45:38,520 - 00:45:46,600 | that the model learns, which is the green units. So what happens now is every time you have a word, | 即图中绿色的单元。因此，现在每当出现一个词时， |
| 361 | 00:45:47,880 - 00:45:55,800 | you just represent that as one hot encoding representation. And you just multiply this | 你只需将其表示为独热编码（one-hot encoding）形式，然后将其与这些权重相乘， |
| 362 | 00:45:56,520 - 00:46:05,000 | with these weights and then you obtain the green representation. And that is your word representation. | 从而得到绿色的表示向量，而这便是你的词向量表示。 |
| 363 | 00:46:09,400 - 00:46:10,840 | Does that make sense? Yeah. | 这样讲清楚了吗？是的。 |
| 364 | 00:46:26,280 - 00:46:38,600 | Yeah. Great question. Yes. Great question. So the question is about what does V correspond to | 是的，非常好的问题。是的，非常好的问题。这个问题是关于V代表什么， |
| 365 | 00:46:38,600 - 00:46:43,160 | and why there's only six? So yes, in this example, we only have six possible words, | 以及为什么只有六个？是的，在这个例子中，我们仅有六个可能的词， |
| 366 | 00:46:44,120 - 00:46:49,720 | which is basically the vocabulary size, just like very kind of a two example, because in | 这实际上就是词汇表的大小，仅是一个非常简单的双词示例，因为 |
| 367 | 00:46:49,800 - 00:46:57,960 | practice, there's many more. So I guess that's one of the challenges with language. So you can | 练习，还有很多种。因此，我猜这便是语言所面临的一项挑战。所以你能够 |
| 368 | 00:46:57,960 - 00:47:05,880 | technically have many variations of words, which is why if you take a word level way to divide your | 从技术上讲拥有大量词语变体，这正是为何若采用词级别的方式将文本切分为词元， |
| 369 | 00:47:05,880 - 00:47:11,560 | text into tokens, you can end up with the vocabulary that's like very big because you need to account | 最终可能导致词汇表变得非常庞大，因为你需要涵盖所有这些变体。 |
| 370 | 00:47:11,560 - 00:47:18,040 | for all the variations of given words. And the other thing that I want to point out is | 针对给定单词的所有变体。另外，我想指出的另一点是 |
| 371 | 00:47:20,360 - 00:47:24,680 | let's suppose you have a vocabulary size of six, and it's the six words that you saw at training | 假设你的词汇表大小为六，即训练时所见的六个单词。 |
| 372 | 00:47:24,680 - 00:47:30,440 | time. But what happens is if at inference time, you have a word that you have not seen at training | 但在推理阶段，若出现一个训练时未曾见过的单词，会发生什么情况 |
| 373 | 00:47:30,440 - 00:47:39,640 | time. And so the answer for that is typically what people do is they reserve a spot for what they | 时间。因此，通常人们的应对方法是预留一个位置，用于表示所谓的“未知词元”或“词汇表外词元”，这本质上可视为一个容纳所有未能识别内容的“桶”。 |
| 374 | 00:47:39,640 - 00:47:50,120 | call an unknown token or out of vocabulary token, which basically can think of it as a bucket for | 所谓“未知词元”或“词汇表外词元”，本质上可视为一个容纳所有未能识别内容的“桶”。 |
| 375 | 00:47:50,120 - 00:47:57,560 | everything that we were not able to identify. So if let's suppose that inference time, you have | 因此，假设在推理阶段，你遇到…… |
| 376 | 00:47:58,520 - 00:48:03,640 | a token that you were not able to identify, they will all take that representation, which is the | 一个你无法识别的词元，它们都会采用该表示形式，即 |
| 377 | 00:48:03,640 - 00:48:13,960 | unknown token representation. And it's by the way something that I guess the word level tokenizer | 未知词元表示。顺便提一句，我认为基于词级别的分词器 |
| 378 | 00:48:13,960 - 00:48:19,720 | has kind of trouble to do because you will have a much bigger chance of having out of vocabulary | 在这方面存在一定困难，因为其面临未登录词（OOV）问题的概率要大得多 |
| 379 | 00:48:19,720 - 00:48:26,840 | tokens. Subword level will have a lower chance. And then character level, I guess you don't have | 词元。子词级别出现该问题的概率较低。而字符级别，我猜你不会遇到这个问题。 |
| 380 | 00:48:26,840 - 00:48:55,640 | that problem. Does that answer your question? Yeah. Great question. So first question is | 这能解答你的疑问吗？是的。非常好的问题。那么第一个问题是： |
| 381 | 00:48:55,640 - 00:49:01,480 | when do you know when you're done? So the thing with the proxy task is when you train your model, | 你如何判断训练何时结束？关于代理任务，关键在于：当你训练模型时， |
| 382 | 00:49:02,040 - 00:49:07,800 | I guess your true objective is to not really learn, I mean in this case, to learn how to predict the | 我猜你真正的目标其实并非真正学习——我的意思是，在本例中，并非真正学习如何预测下一个词。 |
| 383 | 00:49:07,800 - 00:49:14,360 | next word. Your objective is to have meaningful representations. But what you can do is to somehow | 你的目标是获得有意义的表征。但你可以采取的方法是，以某种方式追踪你所追求的代理测试（proxy test）的损失函数， |
| 384 | 00:49:14,360 - 00:49:21,080 | track the loss function for the proxy test that you're pursuing, but then also taking into consideration | 同时也兼顾其他因素。 |
| 385 | 00:49:21,080 - 00:49:29,080 | that this is not necessarily your end goal. So I guess one very reasonable way of going about doing | 这并不一定是你的最终目标。因此，我认为一种非常合理的方法是 |
| 386 | 00:49:29,080 - 00:49:36,120 | this is just to wait until your model converges. So here what you do is you track the loss as a | 等待模型收敛后再进行下一步。具体而言，你需持续跟踪损失值， |
| 387 | 00:49:36,120 - 00:49:42,040 | function of, so there's this term epoch, just how many times your model sees the training set. | 以“轮次（epoch）”为横坐标——即模型遍历整个训练集的次数。 |
| 388 | 00:49:42,600 - 00:49:48,600 | And so you compare these different curves. And when this converges, this is typically like a | 因此，您需对比这些不同的曲线。当该曲线趋于收敛时，通常便是停止训练过程的合适时机，随后即可检验结果是否合理。 |
| 389 | 00:49:48,600 - 00:49:55,320 | good time to stop the training process and just see if that makes sense. Depends on your downstream | 当然，这取决于您的下游任务。但这是其中一种方法。好的，那么您的第二个问题——抱歉，请您重复一下第二个问题。 |
| 390 | 00:49:55,320 - 00:50:01,960 | task, of course. But that's one. Okay, so your second question, sorry, can you repeat the second | [翻译缺失] |
| 391 | 00:50:01,960 - 00:50:22,920 | question? Yeah. Yeah. Oh, great question. So the question is how do you know when the generation | 问题？是的。是的。哦，非常好的问题。问题是：你如何判断生成过程何时结束？ |
| 392 | 00:50:22,920 - 00:50:27,880 | stops? I guess like otherwise it will stop, it will never stop. So yeah, exactly. So you have | 停止？我想，否则它就会一直运行下去，永不停止。所以，没错，正是如此。因此，你需设置 |
| 393 | 00:50:27,880 - 00:50:33,960 | some spatial tokens. Typically you have end of sequence, end of sequence. So typically when you | 若干空间标记（spatial tokens）。通常你会设置“序列结束”标记（end of sequence），即“序列结束”。通常情况下，当 |
| 394 | 00:50:33,960 - 00:50:41,960 | have the end of sequence token generated, then it's when it stops. All right. So second question was | 生成了序列结束标记（end-of-sequence token）后，模型便停止生成。好的。那么第二个问题是： |
| 395 | 00:50:43,720 - 00:50:53,080 | what informs the size of the hidden layer? I would say it's a trade off. Because you want | 是什么决定了隐藏层的大小？我认为这需要权衡取舍。因为您希望 |
| 396 | 00:50:53,160 - 00:50:59,880 | the embedding to be rich enough that it can be informative for your downstream task. So for | 嵌入（embedding）足够丰富，从而能为下游任务提供充分的信息。因此对于 |
| 397 | 00:50:59,880 - 00:51:05,800 | instance, if you want to somehow get an embedding of let's say your sentence, and if you want to, | 举例来说，如果你希望以某种方式获取某个句子的嵌入表示， |
| 398 | 00:51:05,800 - 00:51:11,560 | let's say, do a very, very specialist task, super, you know, like with a lot of different outcomes, | 再比如，你要执行一项非常非常专业化的任务——这类任务往往具有大量不同的输出结果， |
| 399 | 00:51:11,560 - 00:51:17,080 | maybe you want a vector that recaptures that. So maybe you want a bigger vector. But if you | 那么你可能需要一个能充分表征这些信息的向量。因此，你或许需要一个维度更高的向量。但如果你 |
| 400 | 00:51:17,080 - 00:51:24,680 | have like a very simple task, maybe a smaller vector, it makes sense. So I guess the size of your | 执行的任务非常简单，或许向量维度更小，这样才合理。因此，我推测你的 |
| 401 | 00:51:24,680 - 00:51:32,120 | hidden dimension also impacts the complexity of whatever you're running after. Because of course, | 隐藏层维度大小也会影响后续所运行任务的复杂度。因为显然， |
| 402 | 00:51:32,120 - 00:51:37,800 | if you have longer vectors, you'll have more computations. So your inference would be probably | 向量越长，所需计算量就越大，因此你的推理速度可能会变慢。 |
| 403 | 00:51:37,800 - 00:51:44,200 | more expensive, et cetera. So I guess there's a lot of factors. So just to recap, one is how | 更昂贵，等等。因此，我想影响因素有很多。 |
| 404 | 00:51:44,200 - 00:51:51,400 | complicated your downstream task is. Second one is how sensitive are you with like latency, cost, | 首先，是下游任务的复杂程度；其次，您对延迟、成本等指标的敏感度如何； |
| 405 | 00:51:51,400 - 00:51:57,080 | all these things. So it's really a trade off. But out there, you would typically see embeddings of | 因此，这实际上是一种权衡取舍。但在实际应用中，您通常会看到嵌入向量的 |
| 406 | 00:51:57,880 - 00:52:04,520 | who have hundreds or thousands. Of course, you know, these models, they've been growing. So | 拥有数百甚至数千个（参数）。当然，众所周知，这些模型一直在不断增大。因此 |
| 407 | 00:52:05,160 - 00:52:08,360 | number may change. But that's the order of magnitude that you're looking at. | 具体数字可能会变化，但你所关注的数量级大致就是如此。 |
| 408 | 00:52:08,360 - 00:52:17,240 | Right. This is indeed empirical. Yeah. I guess you can also rely on what others found | 没错，这确实是经验性的结论。是的，我想你也可以参考他人已有的研究发现。 |
| 409 | 00:52:17,960 - 00:52:23,240 | and just go from that. Yeah, but 768 and yeah, like these numbers are things that people typically | 然后就从那里开始。是的，但768，还有，诸如此类的数字，通常是人们会采用的。 |
| 410 | 00:52:23,240 - 00:52:30,120 | did. Yeah. Cool. Yeah. | 是的。很好。是的。 |
| 411 | 00:52:30,120 - 00:52:47,000 | Yeah. | 是的。 |
| 412 | 00:52:47,000 - 00:52:54,440 | Yeah. The question is how can you distinguish words that are spelled the same, but in different | 是的。问题在于：如何区分拼写相同但语境不同的词语？ |
| 413 | 00:52:54,440 - 00:53:00,440 | contexts. So you're way ahead of me. So this is basically the basics. And we're going to tackle | 所以你比我领先多了。这基本上就是基础内容。接下来，我们将探讨 |
| 414 | 00:53:01,400 - 00:53:07,240 | methods that can tackle these problems of just contextualizing the word in the sentence. | 能够解决这类问题的方法，即如何在句子中对词语进行上下文化处理。 |
| 415 | 00:53:08,040 - 00:53:20,840 | So yeah. So we'll see that in a bit. Cool. Not on time. So I'll try to get moving. | 所以，是的。稍后我们就会看到这一点。很好。不过时间已超。所以我得赶紧继续了。 |
| 416 | 00:53:21,800 - 00:53:29,400 | So, okay. So now what we did was see how we could learn representations of tokens. | 好的。那么，我们现在做的是了解如何学习词元（token）的表征。 |
| 417 | 00:53:31,000 - 00:53:39,480 | But I guess you may also want to get representations of sentences or pieces of text. | 但我想，你可能还想获得句子或文本片段的表征。 |
| 418 | 00:53:41,000 - 00:53:48,920 | So one very naive way to do that with what we saw before is to take something like the average | 因此，用我们之前看到的方法来实现这一点，一种非常简单直接的方式是取词的平均值， |
| 419 | 00:53:49,800 - 00:53:55,960 | of words, let's say, the word representations. But the problem is you lose a lot of meaning, | 比如说，词向量表示的平均值。但问题在于，你会丢失大量语义信息， |
| 420 | 00:53:55,960 - 00:54:01,800 | you lose the order, you lose, and I guess here, I think you pointed out very well, | 你会丢失词序，会丢失……我想在这里，你指出得非常到位， |
| 421 | 00:54:02,520 - 00:54:07,640 | the representations that you learn are token specific regardless of where they're at. | 你所学习到的表征是针对每个词元（token）特有的，与其所在位置无关。 |
| 422 | 00:54:09,640 - 00:54:18,760 | So that's why we have a class of models that aim at capturing the sequential nature of how | 因此，我们有一类模型旨在捕捉文本呈现时的序列性特征。 |
| 423 | 00:54:18,840 - 00:54:25,640 | text appears. So we're going to talk about RNNs, which stands for recurrent neural network. | 接下来我们将介绍RNN，即循环神经网络（Recurrent Neural Network）。 |
| 424 | 00:54:26,680 - 00:54:37,160 | So what RNNs do is instead of processing words one at a time, what they do is they keep a hidden | 因此，循环神经网络（RNN）所做的，并非逐词处理，而是持续维护一个到目前为止的句子隐式表示，并逐个处理词元。 |
| 425 | 00:54:37,160 - 00:54:45,000 | representation of the sentence so far, and they consider tokens one at a time. | 正如我之前提到的，这一技术实际上早在相当长一段时间前就已被提出。 |
| 426 | 00:54:45,720 - 00:54:52,280 | So as I mentioned before, this technique was actually you introduced like a fair amount of time | 所以，正如我之前提到的，这项技术实际上早在相当长一段时间前就已被提出。 |
| 427 | 00:54:52,280 - 00:55:01,400 | ago, so in the 80s. And what this model does is it takes into consideration the order at which | 以前，即20世纪80年代。该模型的特点在于，它会考虑词语或词元出现的顺序。 |
| 428 | 00:55:01,800 - 00:55:11,240 | words appeared or tokens appeared. And so in this example, you start the, I guess, processing at | 因此，在本例中，您从句子最开头开始——我猜是——进行处理， |
| 429 | 00:55:11,880 - 00:55:18,840 | the very beginning of the sentence, you have some dummy hidden states that is called A, typically | 此时存在一些被称为“A”的虚拟隐藏状态。 |
| 430 | 00:55:18,840 - 00:55:24,920 | noted A or H, it's called a hidden state activation or even sometimes a context vector. | 记为 A 或 H，它被称为隐状态激活值，有时也称为上下文向量。 |
| 431 | 00:55:26,440 - 00:55:33,880 | And you have some kind of a module that takes into account the hidden state so far, | 并且你有一个模块，用于综合考虑截至目前的隐状态， |
| 432 | 00:55:34,840 - 00:55:44,600 | and the word at time step T. So here, time step one. So here, what it does is it takes in | 以及时间步 T 处的单词。此处为时间步一。因此，该模块的作用是接收 |
| 433 | 00:55:45,800 - 00:55:51,320 | the meaning of the sentence so far and takes into consideration the words that is happening now. | 当前句子的含义，并同时考虑正在发生的词语。 |
| 434 | 00:55:52,200 - 00:55:59,880 | And it produces an output vector that here can be used to try to predict the next word. So for | 并生成一个输出向量，此处可用于尝试预测下一个词。因此， |
| 435 | 00:55:59,880 - 00:56:07,720 | instance, here, we have this hidden state and this representation of the words that then you | 例如，此处我们拥有这一隐状态以及对词语的这种表征，随后你 |
| 436 | 00:56:07,720 - 00:56:15,400 | have some matrix multiplications in this blue box, and you have an output vector that you try to | 此蓝色框内包含若干矩阵乘法运算，同时生成一个输出向量，用于训练模型以预测下一个词。 |
| 437 | 00:56:16,440 - 00:56:24,600 | train on predicting the next words. And then you keep on doing that by | 然后，你通过持续维护这一隐藏状态、持续追踪该隐藏状态，不断重复这一过程。 |
| 438 | 00:56:25,480 - 00:56:34,360 | keeping this hidden state, keeping track of this hidden state. And so you repeat the process. | 因此，你反复执行该流程。 |
| 439 | 00:56:34,920 - 00:56:43,320 | And I guess the way you would interpret this hidden state is it's a representation of the | 我想，你对这一隐藏状态的理解方式是：它代表了截至目前为止的序列处理过程。 |
| 440 | 00:56:44,280 - 00:56:54,840 | sequence process so far. So the good thing with RNNs is now the word order matters. | 因此，RNN 的一个优点在于，此时词序变得重要了。 |
| 441 | 00:56:56,840 - 00:57:02,120 | And you're also able to encode the sentence in a more natural way. | 同时，你也能以更自然的方式对句子进行编码。 |
| 442 | 00:57:04,840 - 00:57:11,640 | So let's see roughly how it works. So we have the same favorite example, so cute teddy bear is | 那么，我们来大致看看它的工作原理。 |
| 443 | 00:57:11,640 - 00:57:19,560 | reading. So you would have the token A, you find the one that includes vector, you pass it through | 我们沿用之前那个经典示例：一只可爱的泰迪熊正在阅读。 |
| 444 | 00:57:19,560 - 00:57:27,880 | your network, you compute the hidden states, you try to predict cute. But then you keep track of the | 因此，你首先获得词元 A，接着找到包含该词元的向量，将其输入网络，计算隐藏状态，并尝试预测“cute”（可爱的）。但随后，你会持续追踪该过程。 |
| 445 | 00:57:27,880 - 00:57:36,600 | hidden states. And then you input that into another module. And then you also consider the next words. | 隐藏状态。然后将这些隐藏状态输入到另一个模块中。同时，你还需考虑后续的词语。 |
| 446 | 00:57:37,240 - 00:57:43,000 | So you consider not only the word itself, but also the hidden states of the sentence so far, | 因此，你不仅考虑当前词语本身，还考虑到目前为止句子的隐藏状态， |
| 447 | 00:57:43,000 - 00:57:47,240 | and you try to predict the next word again, and again and again. | 并反复尝试预测下一个词语，一次又一次地进行预测。 |
| 448 | 00:57:51,080 - 00:58:00,760 | So this is RNN. So RNNs were used for a bunch of tasks, and just like mapping that | 因此，这就是循环神经网络（RNN）。 |
| 449 | 00:58:01,240 - 00:58:08,280 | to the categories that we saw before. For classification purposes, you can basically | RNN 曾被用于大量任务，其方式与我们之前看到的类别映射类似。 |
| 450 | 00:58:08,280 - 00:58:15,320 | use the hidden states of the last word in your sentence. For instance, if you want to predict | 在分类任务中，你基本上可以使用句子中最后一个词所对应的隐藏状态。例如，若你想进行预测 |
| 451 | 00:58:16,760 - 00:58:23,560 | review, like the sentiment of a review, you would take basically the last vector here and try to | 评论分析，例如评论的情感倾向，你基本上会取此处最后一个向量，并尝试 |
| 452 | 00:58:23,560 - 00:58:28,520 | project it into the space of the predictions or the labels that you want to predict on. So for | 将其投影到预测结果或你希望预测的标签所对应的空间中。因此， |
| 453 | 00:58:28,600 - 00:58:32,840 | instance, if you want positive or negative, we basically project that vector into that space. | 举例来说，若需判断正面或负面情感，我们基本上会将该向量投影至该空间。 |
| 454 | 00:58:33,400 - 00:58:39,480 | You can do that here. For multi-classification, so you would basically have the representation | 你可以在此处执行该操作。对于多分类任务，你基本上会采用目标词元的表征， |
| 455 | 00:58:39,480 - 00:58:47,480 | of the token of interest, and you would project that. Or for generation, you would basically | 然后对该表征进行投影。而对于生成任务，你则基本会 |
| 456 | 00:58:47,480 - 00:58:57,480 | process the whole source text and then have kind of a context vector, a.k.a. activation vector, | 先处理整个源文本，再得到一个上下文向量（即激活向量）。 |
| 457 | 00:58:58,040 - 00:59:06,920 | hidden states at the end of your processing, which will then be used to decode the output | 处理结束时的隐藏状态，随后将用于解码输出 |
| 458 | 00:59:06,920 - 00:59:16,520 | prediction. This is how you would use an RNN for each of these tasks. So the reason why | 预测。你正是以这种方式将RNN应用于上述每一项任务。因此， |
| 459 | 00:59:17,560 - 00:59:25,640 | you have not really heard of RNNs these days is because they had some pros with a lot of cons. | 如今你实际上很少听说RNN，是因为它们虽具有一些优势，但缺点更多。 |
| 460 | 00:59:26,600 - 00:59:34,520 | So one of the cons is that the meaning of the sentence is basically solely encapsulated into | 因此，其中一个缺点是，句子的含义基本上完全封装于该隐藏状态中。 |
| 461 | 00:59:34,520 - 00:59:43,640 | this hidden state. So you have this problem of long range dependencies, which basically | 因此，你会遇到长程依赖问题，这本质上会削弱模型“记忆”其过去所见内容的能力。 |
| 462 | 00:59:45,960 - 00:59:52,280 | like impacts your ability to quote unquote remember what the model saw in the past, |  |
| 463 | 00:59:53,160 - 00:59:59,960 | which is why you have another class of models that try to build on RNNs. So this one is called | 这正是为何出现了另一类试图在RNN基础上构建的模型。这类模型被称为 |
| 464 | 00:59:59,960 - 01:00:10,920 | LSTMs, long short-term memory. And the goal of that extension is to have a way to somehow | LSTM（长短期记忆网络）。该扩展的目标是提供一种方法，以某种方式 |
| 465 | 01:00:11,560 - 01:00:18,840 | keep track of the things that are quote unquote important to remember on top of the hidden | 跟踪那些被引述为“重要需记住”的信息，同时保留隐藏状态。 |
| 466 | 01:00:19,480 - 01:00:24,680 | state that we talked about. So here you have A of t, which is your activation, | 我们之前讨论过的状态。因此，此处的 A(t) 即为你的激活值， |
| 467 | 01:00:26,440 - 01:00:31,320 | like basically the sequence so far encoded in there. And then you have another | 本质上是到目前为止已编码的序列。接着，你还需要追踪另一个量， |
| 468 | 01:00:32,680 - 01:00:37,080 | quantity that you track that is called the cell states. It's going to be noted c here. | 称为细胞状态（cell states），此处记作 c。 |
| 469 | 01:00:39,080 - 01:00:47,080 | So this architecture aims at improving that piece, but I guess it was not perfect either. | 因此，这种架构旨在改进该部分，但我想它也并非尽善尽美。 |
| 470 | 01:00:49,240 - 01:00:59,320 | But yeah, so that was like the main issue of RNN-based methods, which is that they have this | 但没错，这正是基于RNN方法的主要问题，即它们存在 |
| 471 | 01:00:59,320 - 01:01:04,040 | issue of kind of forgetting what was in the past. So you will see in the literature that this | 一种倾向于遗忘过去信息的问题。因此，您会在文献中看到这一现象 |
| 472 | 01:01:04,040 - 01:01:11,160 | phenomenon is called vanishing gradients. And the reason why it's called that way, so I know we're | 这一现象被称为梯度消失。 |
| 473 | 01:01:11,160 - 01:01:17,080 | kind of running out of time, but I'm going to just explain that part. So in order for you | 它之所以被称为“梯度消失”，原因如下——我知道时间所剩无几，但我还是简要解释一下这部分。 |
| 474 | 01:01:18,040 - 01:01:26,840 | to predict, let's say, the last words, you're basically dependent on every hidden state that came before that. | 为了预测最后一个词，你实际上依赖于此前出现的每一个隐藏状态。 |
| 475 | 01:01:30,280 - 01:01:38,760 | So far so good. And so whenever you want to update the weights of your model to match | 目前一切顺利。因此，每当您希望更新模型的权重以使此处的预测 |
| 476 | 01:01:39,480 - 01:01:44,760 | the prediction here with the actual prediction, when you do the back propagation, | 与实际预测结果相匹配时，在执行反向传播过程中， |
| 477 | 01:01:45,720 - 01:01:55,560 | you somehow need to take into account that the loss, the value here is basically not only a matter | 您必须以某种方式将损失（此处的数值）纳入考量——该值本质上不仅取决于单一因素 |
| 478 | 01:01:55,560 - 01:02:00,200 | of this computation, but also this computation or this computation that basically happened in a | 这一计算过程，而且还是以顺序方式进行的此类计算或该类计算。 |
| 479 | 01:02:00,200 - 01:02:12,040 | sequential matter. So you have this kind of, this phenomenon of trying to, I guess, back propagate | 因此，你就会遇到这样一种现象：试图（我猜）沿时间方向进行反向传播。 |
| 480 | 01:02:12,040 - 01:02:18,840 | through time. But the problem is in practice, when you kind of write that down, so it's a very ugly | 但问题在于实际操作中，当你将其写下来时，结果会非常难看。 |
| 481 | 01:02:18,840 - 01:02:26,600 | formula, but when you write that down, it ends up being a product of a bunch of quantities | 公式，但当你将其写下来时，最终会变成一系列量的乘积 |
| 482 | 01:02:28,280 - 01:02:34,520 | that can, so if it's greater than one, then it's exploding. If it's less than one, it's vanishing, | 这些量可以——因此，若其值大于一，则结果将爆炸性增长；若小于一，则结果将趋于消失， |
| 483 | 01:02:34,520 - 01:02:39,320 | because if you multiply a lot of things that are less than one, it just goes to zero. So I guess | 因为如果你将许多小于一的数相乘，结果就会趋近于零。所以我想 |
| 484 | 01:02:39,320 - 01:02:44,680 | if you have something that you're trying to update that goes to zero, you basically have | 如果你正在尝试更新某个趋近于零的量，那么你基本上会遇到 |
| 485 | 01:02:44,680 - 01:02:50,280 | trouble just like doing your updates. So that's a high level intuition. This is not the focus of | 与执行更新本身类似的困难。因此，这是一种高层次的直观理解。这并非本课程的重点， |
| 486 | 01:02:50,280 - 01:02:55,560 | this class, which is why I'm not going into the detail of these ugly formulas, but I hope you | 这也是我未深入讲解这些复杂公式的原因，但我希望你能 |
| 487 | 01:02:55,560 - 01:03:02,520 | get the idea that for remembering things from the past, it's not doing a great job because of this | 得出这样一个观点：由于这种特性，它在记忆过去事物方面表现不佳。 |
| 488 | 01:03:03,480 - 01:03:15,800 | sequential, I guess, characteristic. Does that make sense? Okay, I hope the next thing will make | 我想这是一种“顺序性”特征。这说得通吗？好的，希望接下来的内容能让您更明白。 |
| 489 | 01:03:15,800 - 01:03:23,640 | it more sense, but before that, I'll just recap what we saw. So our goal is to represent text. | 但在此之前，我先简要回顾一下我们已看到的内容。我们的目标是表示文本。 |
| 490 | 01:03:24,360 - 01:03:30,840 | So we first started with representing words or tokens, which was what we tried to do with | 因此，我们首先从表示词语或词元开始，这正是我们尝试用词向量（word2vec）实现的目标。 |
| 491 | 01:03:30,920 - 01:03:39,160 | word 2-vec. And we saw that it was a good way to leverage proxy tasks to learn this representation, | 我们发现，利用代理任务来学习这种表示是一种有效的方法， |
| 492 | 01:03:39,800 - 01:03:46,200 | but we had a bunch of limitations. And one of them that you mentioned was that this was not | 但这种方法存在诸多局限性。其中一项你已提到的局限是，它并非 |
| 493 | 01:03:46,200 - 01:03:53,480 | aware of the context, and also the word ordered didn't count. And so you have this other class | 了解上下文，且“ordered”一词不计入考量。因此，你还有另一类方法 |
| 494 | 01:03:53,480 - 01:04:03,320 | of methods that is able to take into consideration the words, but then they have some trouble keeping | 能够兼顾词语信息，但在序列变得极长时，它们在跟踪信息方面会遇到困难。 |
| 495 | 01:04:03,320 - 01:04:09,560 | track of things when the sequence gets very long. And you have this problem of vanishing gradients | 于是便出现了梯度消失问题。 |
| 496 | 01:04:10,200 - 01:04:15,240 | or long range dependencies. So whenever you see this term, it's basically referring to that. | 或长程依赖关系。因此，每当您看到这一术语时，基本指的就是这一点。 |
| 497 | 01:04:16,840 - 01:04:21,320 | And also another thing that I have not mentioned, but the computations are very slow. | 此外，还有另一点我尚未提及，即计算速度非常慢。 |
| 498 | 01:04:22,280 - 01:04:28,200 | So when you want to train these models at training time, in order to predict this word, | 因此，在训练这些模型时（即训练阶段），为了预测该词， |
| 499 | 01:04:29,000 - 01:04:37,240 | you basically need to compute all the seed and state before. So when your sequence gets very long, | 你基本上需要预先计算所有种子和状态。因此，当你的序列变得非常长时， |
| 500 | 01:04:37,880 - 01:04:41,880 | it just takes a very long time. | 计算所需时间就会变得极长。 |
| 501 | 01:04:41,880 - 01:04:54,520 | So for all of these reasons, for, I guess, what reasons? So for the fact that | 因此，出于所有这些原因，我猜，是出于哪些原因？所以，就这一事实而言…… |
| 502 | 01:04:56,520 - 01:05:05,240 | the model has trouble remembering things from the past, people have tried having more direct | 该模型难以记住过去的信息，人们曾尝试在当前内容与过去内容之间建立更直接的联系。 |
| 503 | 01:05:05,240 - 01:05:11,560 | connections between something and the thing from the past. And this is the idea behind | 这正是注意力机制背后的核心思想。 |
| 504 | 01:05:12,360 - 01:05:22,440 | attention. So what attention does is it tries to have a direct link between what we're trying to | 因此，注意力机制的作用是，在我们当前处理的内容与相关信息之间建立直接关联。 |
| 505 | 01:05:22,440 - 01:05:30,600 | predict and something from the past. So in this example, let's suppose I'm trying to translate | 预测以及来自过去的信息。因此，在这个例子中，假设我正尝试将一句英文翻译成法文。 |
| 506 | 01:05:31,160 - 01:05:37,960 | an English sentence into a French one. So here, I guess the input sentence is given, | 所以在这里，我猜输入句子是给定的， |
| 507 | 01:05:37,960 - 01:05:42,760 | I'm computing the hidden states, I'm processing words one at a time, this is my traditional | 我正在计算隐藏状态，逐词处理，这是我的传统方法。 |
| 508 | 01:05:42,760 - 01:05:48,760 | RNN. So AQ Teddy Bear is reading, so here I have a hidden state that I'm then decoding. | 循环神经网络（RNN）。因此，AQ泰迪熊正在阅读，此处我有一个隐状态，随后对其进行解码。 |
| 509 | 01:05:50,280 - 01:05:58,040 | And you can imagine that when wanting to generate the next word of my translation, | 你可以设想，在生成译文的下一个词时， |
| 510 | 01:05:58,120 - 01:06:07,320 | it would be great if I knew what word I'm trying to predict. Or in other words, | 若我能知道我正试图预测的是哪个词，那将非常有利。或者说， |
| 511 | 01:06:07,320 - 01:06:16,200 | it would be great if I could take a peek at a certain area of the input text. So the idea | 如果我能快速浏览输入文本的某个特定区域，那就太好了。因此， |
| 512 | 01:06:16,200 - 01:06:24,040 | behind attention is to have a direct link between what you're trying to predict and things before. | 注意力机制的核心思想，是在你试图预测的内容与之前的内容之间建立直接关联。 |
| 513 | 01:06:24,520 - 01:06:31,640 | This is the idea behind attention. And so it was introduced in 2014. And yeah, | 这就是注意力机制背后的理念。它于2014年被提出。是的， |
| 514 | 01:06:31,640 - 01:06:41,080 | again, this is trying to kind of solve for these long range dependencies issues. | 同样，这旨在解决长程依赖性问题。 |
| 515 | 01:06:43,960 - 01:06:50,120 | And so, yeah, this example, we want to do that. And this concept is going to actually be key | 因此，是的，我们希望在此示例中实现这一点。而这一概念实际上将成为本课程的关键内容。 |
| 516 | 01:06:50,120 - 01:06:57,160 | for this class. Because we're going to see that the attention mechanism is the thing that is going | 因为我们将看到，注意力机制正是实现这一目标的核心所在。 |
| 517 | 01:06:57,160 - 01:07:04,600 | to make everything, I mean, most of the things work. And this is actually the main principle | 以使所有（我是指大部分）事物正常运行。而这实际上正是其核心原则。 |
| 518 | 01:07:05,240 - 01:07:12,120 | that the transformer paper relies on. So the transformer, which is the core architecture | 变压器（Transformer）论文正是基于这一原则。因此，我们将在此课程中学习的这一核心架构—— |
| 519 | 01:07:12,120 - 01:07:18,200 | that we will see in this class, has been introduced, like was introduced in 2017, | 变压器（Transformer），于2017年首次提出。 |
| 520 | 01:07:18,200 - 01:07:25,320 | in this paper named attention is all you need. So even from the title, you can see that, you know, | 本文题为《注意力机制就是你所需要的》。因此，仅从标题便可看出， |
| 521 | 01:07:25,320 - 01:07:32,520 | the authors wanted to just rely on that on that part. So what the authors tried to do was to move | 作者希望仅依赖该部分（即注意力机制）。因此，作者试图摆脱 |
| 522 | 01:07:32,520 - 01:07:42,440 | away from these sequential way of processing the text. And instead let the model just have | 这种按顺序处理文本的方式，转而让模型直接具备 |
| 523 | 01:07:42,440 - 01:07:51,160 | direct connections with all parts of the text at once. So that is called self attention. | 与文本所有部分同时建立直接连接。这种机制被称为自注意力（self-attention）。 |
| 524 | 01:07:52,280 - 01:07:57,160 | So they tried that on translation tasks. And they just realized that, you know, | 因此，他们将该方法应用于翻译任务，并很快意识到——你知道的—— |
| 525 | 01:07:57,160 - 01:08:05,160 | it was giving great results. So back to the example that we're still using acute teddy bear is reading. | 它取得了极佳的效果。现在我们回到仍在使用的例子：一只急性子的泰迪熊正在阅读。 |
| 526 | 01:08:05,880 - 01:08:14,200 | Here, what we would say is that in order to compute the representation of the token teddy bear, | 这里，我们要说的是：为了计算“teddy bear”这个词元的表征， |
| 527 | 01:08:15,720 - 01:08:22,360 | we're going to look at all the other tokens in the sequence at once. | 我们将同时关注序列中所有其他词元。 |
| 528 | 01:08:24,360 - 01:08:30,920 | And directly with direct links. So I guess back to your question. Here we would have a | 并通过直接连接实现。因此，回到你的问题：此处我们会拥有一个 |
| 529 | 01:08:30,920 - 01:08:35,880 | representation of teddy bear that would be unique to the context that it is part of. | 泰迪熊的表征，该表征在它所处的具体语境中具有唯一性。 |
| 530 | 01:08:36,680 - 01:08:42,440 | So back to your question about river bank and robbing a bank, like here the bank would have | 因此回到你关于“河岸”和“抢劫银行”的问题——在此例中，“bank”一词便具有不同的表征。 |
| 531 | 01:08:43,320 - 01:08:51,400 | different representations. So this is the idea. I guess does the idea roughly make sense? | 这就是该理念的核心。我想，这一理念的大致含义是否说得通？ |
| 532 | 01:08:52,200 - 01:08:58,760 | And again, this is called the self attention mechanism. | 同样，这被称为自注意力机制。 |
| 533 | 01:08:59,640 - 01:09:10,520 | But how am I doing on time? Okay. Cool. So this is the idea. So now I'm going to just | 但我时间还够吗？好的，很好。这就是核心思想。接下来我将介绍 |
| 534 | 01:09:10,520 - 01:09:16,440 | introduce another set of ideas, which is more terminology, but it's going to be very important. | 另一组概念——更多是术语性内容，但它们将极为重要。 |
| 535 | 01:09:16,760 - 01:09:26,120 | So when you want to express something in terms of something else, we use the words key, sorry, | 因此，当您希望用某物来表达另一物时，我们会使用“键”（key）一词，抱歉， |
| 536 | 01:09:26,680 - 01:09:35,480 | query key and value QK and V. So in this example, our goal is to figure out | 查询（query）、键（key）和值（value），即 Q、K 和 V。因此，在本例中，我们的目标是确定 |
| 537 | 01:09:37,240 - 01:09:44,680 | what other tokens is the query teddy bear more similar to. So here the question is, | 查询“泰迪熊”与其他哪些词元（tokens）更为相似。因此，此处的问题是， |
| 538 | 01:09:44,680 - 01:09:51,000 | okay, you have a query and you want to see what other tokens are most similar. | 好的，你有一个查询向量，你想了解哪些其他词元与它最相似。 |
| 539 | 01:09:52,600 - 01:10:00,120 | And so what you're going to do is to look at all the other tokens, which are basically composed of | 因此，你需要考察所有其他词元，而这些词元本质上由键（keys）和值（values）构成。 |
| 540 | 01:10:01,480 - 01:10:09,320 | keys and values. So we're going to compare the query to the key to quantify how similar | 所以我们将用查询向量与键向量进行比较，以量化它们之间的相似程度。 |
| 541 | 01:10:09,320 - 01:10:14,600 | your query is to the given key and take the corresponding value. | 你的查询将针对给定的键，并获取对应的值。 |
| 542 | 01:10:16,680 - 01:10:20,920 | So we'll see that in this example. So let's suppose you want to express teddy bear in terms of | 我们将在本例中看到这一点。假设你想用其他所有词来表达“泰迪熊”。 |
| 543 | 01:10:20,920 - 01:10:26,360 | everything else. What you're going to do is you're going to take the query teddy bear and you're going | 你将执行的操作是：以“泰迪熊”作为查询，然后 |
| 544 | 01:10:26,360 - 01:10:36,040 | to compare that query with all the other keys to see which elements is more similar and then wait | 将该查询与所有其他键进行比较，以确定哪些元素更为相似，然后等待 |
| 545 | 01:10:36,040 - 01:10:46,600 | to more similar ones and take their associated value. So that's a very high level idea of | 与更相似的那些键关联，并获取其对应的值。因此，这是关于这些机制运作方式的一个高度概括性概念。 |
| 546 | 01:10:46,600 - 01:10:51,880 | is how these things are. Of course, we're going to see exactly how they work, but that's the general idea. | 这些机制的工作原理即如此。当然，我们后续将详细探究其具体运作方式，但以上便是其基本思想。 |
| 547 | 01:10:55,000 - 01:11:02,680 | Okay, cool. And speaking of query and key and value, we will also see that one benefit of | 好的，很好。说到查询（query）、键（key）和值（value），我们还将看到，以这种方式表达的一个优势在于， |
| 548 | 01:11:02,760 - 01:11:11,720 | expressing things this way is that we can express doing this self-attention computation across the | 我们可以用矩阵形式在整个序列上执行这种自注意力（self-attention）计算。 |
| 549 | 01:11:11,720 - 01:11:22,280 | whole sequence in a matrix format. And GPUs love matrices. So it's really like made for the hardware | 而GPU非常擅长处理矩阵运算，因此这种表达方式实际上就是为硬件量身定制的。 |
| 550 | 01:11:22,280 - 01:11:29,480 | that we have. And I guess what I mentioned here can be expressed in a form of softmax | 我们所拥有的。我想我在此提到的内容可用查询（query）与键（key）的softmax形式来表达。 |
| 551 | 01:11:30,120 - 01:11:39,720 | of the query and the key. It's basically a way to get some kinds of weights of which values will | 这本质上是一种为各个值分配权重的方法，用以表明哪些值将更为重要。 |
| 552 | 01:11:39,720 - 01:11:43,800 | be more important. So for instance, if a value is more important, you have bigger weights and | 例如，若某个值更为重要，则其对应的权重就更大。 |
| 553 | 01:11:43,800 - 01:11:49,640 | another one less important, you have a smaller weight and you basically multiply that by the value. | 另一个重要性较低的指标，其权重较小，你基本上将其乘以对应数值。 |
| 554 | 01:11:51,320 - 01:11:58,360 | So don't worry, we'll have a detailed example after. So if it still feels very, you know, | 所以别担心，之后我们会给出一个详细示例。如果目前听起来仍非常——你知道的—— |
| 555 | 01:11:58,360 - 01:12:08,440 | high level fuzzy, don't worry, we'll have a detailed walkthrough. And yes, so this is how it works. | 抽象模糊，请放心，我们随后会进行详细讲解。没错，这就是其运作方式。 |
| 556 | 01:12:08,440 - 01:12:17,080 | Okay, cool. Any questions on how self, what self-attention is? Yeah. | 好的，很好。关于“自注意力”（self-attention）机制，大家有什么问题吗？是的。 |
| 557 | 01:12:28,360 - 01:12:45,400 | Great question. So the question is, what is value? What is key? I guess how do you get those? What | 这是个非常好的问题。问题是：什么是“值”（value）？什么是“键”（key）？我想大家可能还想知道：这些量是如何得到的？ |
| 558 | 01:12:45,400 - 01:12:50,440 | do they mean? So first of all, I just want to say that these quantities, they're learned. | 它们又分别代表什么含义？首先，我想强调一点：这些量都是通过学习得到的。 |
| 559 | 01:12:51,160 - 01:12:56,680 | So you are not fixing them. But from an interpretation standpoint, you can interpret | 因此你并未修正它们。但从解释的角度来看，你可以理解为： |
| 560 | 01:12:56,760 - 01:13:05,400 | that the key is there for you to figure out which one is most similar to the query. And the value is | 键（key）的作用在于帮助你判断哪一个元素与查询最相似；而值（value）则是 |
| 561 | 01:13:05,400 - 01:13:13,320 | the actual value that is associated with that with that element. So here, you will have something like | 与该元素实际关联的具体数值。因此，此处你会得到类似如下结构的内容： |
| 562 | 01:13:14,360 - 01:13:20,360 | you want to express this in terms of all the values. So the weights in your weighted average | 你想用所有这些值来表达该结果。因此，你加权平均中的权重 |
| 563 | 01:13:20,360 - 01:13:26,280 | will be basically the dot product between basically between the query and the key. | 基本上就是查询（query）与键（key）之间的点积。 |
| 564 | 01:13:26,280 - 01:13:33,320 | And the value will be the actual vector that we use. But again, these things are learned and | 而值（value）则是我们实际使用的向量。但同样，这些参数都是通过学习得到的。 |
| 565 | 01:13:33,320 - 01:13:37,720 | there's something I've not mentioned, but you mentioned it correctly. So we're going to actually do | 有件事我之前没提过，但你准确地指出了它。因此，我们实际上将进行 |
| 566 | 01:13:37,720 - 01:13:43,240 | projections to obtain these quantities. And these projections are actually learned by the model. | 投影运算来获取这些量。而这些投影实际上由模型学习得到。 |
| 567 | 01:13:43,240 - 01:13:59,640 | That's good. Okay, cool. So with that, we have 15 minutes to talk about the architecture. | 很好。好的，太棒了。那么，接下来我们有15分钟时间来讨论该架构。 |
| 568 | 01:14:02,280 - 01:14:02,840 | Okay, so | 好的，那么 |
| 569 | 01:14:05,960 - 01:14:11,480 | at a very high level, in order to make the self-attention mechanism happen, | 在极高层面，为实现自注意力机制， |
| 570 | 01:14:12,200 - 01:14:19,880 | the authors propose an architecture that is composed of two parts, an encoder, which is on | 作者提出了一种由两部分组成的架构：一个编码器，位于 |
| 571 | 01:14:19,880 - 01:14:27,960 | the left side, and a decoder, which is on the right side. So the application that they have | 左侧为编码器，右侧为解码器。因此，他们所应用的任务是翻译。 |
| 572 | 01:14:27,960 - 01:14:36,360 | is translation. So what we'll go through the encoder is the input text in your source language. | 我们将输入文本（即源语言文本）送入编码器进行处理。 |
| 573 | 01:14:37,320 - 01:14:41,640 | And what is going to go through the decoder is the target language that you're predicting. | 而送入解码器的则是您所预测的目标语言文本。 |
| 574 | 01:14:43,800 - 01:14:52,680 | So the high level idea is you're going to compute meaningful embeddings from your input text | 因此，高层次的思路是：通过编码器处理输入文本，从而计算出具有实际意义的嵌入表示。 |
| 575 | 01:14:53,560 - 01:14:59,960 | by passing them through the encoder. And you want that self-attention mechanism to apply, | 并且你希望应用这种自注意力机制， |
| 576 | 01:15:00,280 - 01:15:06,440 | meaning you want to compute representations of each token as a function of others. | 即希望将每个词元的表征计算为其他词元的函数。 |
| 577 | 01:15:07,880 - 01:15:14,200 | And you do that by using a layer called the attention layer. So multi-head, | 你通过使用一种称为“注意力层”的结构来实现这一点。因此是多头注意力层， |
| 578 | 01:15:14,200 - 01:15:20,600 | attention layer, but multi-head is just doing this computation in different ways to just allow | 但“多头”仅指以不同方式执行该计算，以便模型能够学习不同的表征或不同的投影。 |
| 579 | 01:15:20,600 - 01:15:27,320 | the model to learn different representations or different projections. But the idea here is | 但此处的核心思想是 |
| 580 | 01:15:27,960 - 01:15:36,120 | you're going to input your input text, and all the tokens in your input text | 你将输入你的文本，而该文本中的所有词元（tokens） |
| 581 | 01:15:37,000 - 01:15:42,520 | are going to attend to one another. So for instance, a cute teddy bear is reading, | 将彼此进行注意力计算。例如，“一只可爱的泰迪熊正在阅读”， |
| 582 | 01:15:42,520 - 01:15:50,200 | you're going to compute the representation of all the tokens in this text, basically as a | 你将计算该文本中所有词元的表征，本质上是作为 |
| 583 | 01:15:50,200 - 01:15:55,880 | function of others. And you're going to do that with the encoder. So here with the multi-head | 其他人的功能。而你将通过编码器来实现这一点。因此，此处采用多头 |
| 584 | 01:15:55,880 - 01:16:03,800 | attention, and then you have a feedforward layer, which is just to kind of let the model learn | 注意力机制，随后是一个前馈层，其作用是让模型学习 |
| 585 | 01:16:03,800 - 01:16:11,480 | another kind of projection. And what you're going to obtain at the end of your encoding process is | 另一种类型的投影。在编码过程结束时，你将获得 |
| 586 | 01:16:13,000 - 01:16:17,160 | rich representations of the tokens from the input sentence. | 输入句子中各词元的丰富表征。 |
| 587 | 01:16:17,240 - 01:16:27,000 | So far so good. But now your goal is to actually translate the input sentence. So what you're going | 目前一切顺利。但接下来，你的目标是实际翻译输入句子。因此，你将 |
| 588 | 01:16:27,000 - 01:16:35,640 | to do is to start your translation with, let's suppose, the beginning of sentence token, | 以起始句标记开始你的翻译，我们假设如此， |
| 589 | 01:16:35,640 - 01:16:44,040 | it's your first token. And what you're going to do is use all the representations from your input | 这是你的第一个词元。接下来，你将利用输入句子中的所有表示来确定下一个要预测的内容。 |
| 590 | 01:16:44,040 - 01:16:53,000 | sentence in order to figure out what to predict next. So this, what I just said, is the cross | 因此，我刚才所说的，就是交叉注意力层，也就是第二个存储模块。 |
| 591 | 01:16:55,240 - 01:17:02,520 | attention layer, which is the one that is the second store. This one, which basically, | 这一层，本质上…… |
| 592 | 01:17:03,320 - 01:17:07,000 | you know, you see, I'm not sure if you see the arrows, but there are two arrows coming from the | 你知道，你看，我不确定你是否看到了箭头，但有两个箭头来自编码器， |
| 593 | 01:17:07,000 - 01:17:13,400 | encoder, one arrow coming from the decoder. Can anyone tell me what the error from the decoder | 一个箭头来自解码器。有谁可以告诉我，解码器输出的这个误差 |
| 594 | 01:17:14,280 - 01:17:15,960 | represents? Is it query, key, or value? | 代表什么？是查询（query）、键（key）还是值（value）？ |
| 595 | 01:17:22,760 - 01:17:31,720 | Yes, there is one over three, thirty, three percent chance. Who wants to try? Is the key? Okay. | 是的，概率约为三分之一，即百分之三十三。谁想尝试一下？是关键词吗？好的。 |
| 596 | 01:17:32,680 - 01:17:41,640 | Hmm. Query. Okay. So the way to think about it is you're trying to ask yourself, | 嗯，查询。好的。思考这个问题的方法是，你要问自己： |
| 597 | 01:17:42,600 - 01:17:51,880 | what are the words from the input that matter? Right. So basically, you want to know, given | 输入中哪些词语是关键的？对吧。因此，你本质上想了解的是，在给定条件下 |
| 598 | 01:17:51,880 - 01:17:59,960 | your query, what are the elements from the input that matter? So here, this arrow is indeed the | 你的查询是：输入中哪些元素是关键的？因此，此处这个箭头确实代表 |
| 599 | 01:17:59,960 - 01:18:06,840 | query, because this is the thing that you want to figure out. And the keys and values are actually | 查询，因为这是你希望推断出的内容。而键（keys）和值（values）实际上 |
| 600 | 01:18:06,840 - 01:18:15,400 | coming from the encoder, which are basically coming from the input sequence. And then you have | 来自编码器，本质上源自输入序列。接着你有 |
| 601 | 01:18:15,400 - 01:18:24,680 | another attention layer, which is this one. And that one is trying to figure out what other | 另一个注意力层，即此处所示的这一层。该层旨在确定在解码输出句子时，哪些其他词元对预测下一个词元有用。 |
| 602 | 01:18:24,760 - 01:18:31,320 | tokens of the output sentence that you're decoding is going to be useful to predict the next token. | 因此，假设你开始解码，并说道： |
| 603 | 01:18:32,440 - 01:18:35,800 | So let's suppose you, you know, start decoding and you say, | 假设你，你知道，开始解码并说： |
| 604 | 01:18:37,080 - 01:18:42,760 | en nous sans pollution, which is in French, to predict the next word, you want to basically | “en nous sans pollution”是法语，用于预测下一个词时，你本质上需要 |
| 605 | 01:18:42,760 - 01:18:50,920 | figure out where the tokens translated so far, they are going to be useful to predict the next | 判断到目前为止已翻译的词元将如何有助于预测下一个 |
| 606 | 01:18:50,920 - 01:18:58,280 | word. So this is what this attention layer is about. And it's called masked, because it only looks | 词。这正是该注意力层的作用所在。它被称为“掩码式”，因为它仅关注 |
| 607 | 01:18:59,320 - 01:19:07,000 | at the tokens translated so far. It does not look at tokens that were not translated, because, | 关注目前已翻译的词元。它不会查看尚未翻译的词元，因为 |
| 608 | 01:19:07,000 - 01:19:11,800 | of course, they were not translated. So there's no way, like on the right side of the, of the token | 显然，这些词元尚未被翻译。因此，无法像在待预测词元的右侧那样进行处理。 |
| 609 | 01:19:11,880 - 01:19:21,240 | that you're trying to predict. Cool. So at a very high level, you have this attention layer, | 很好。因此，在非常高的抽象层次上，你拥有这一注意力层， |
| 610 | 01:19:21,240 - 01:19:27,960 | which is present in the encoder, which is present in the decoder, but it has several, I guess, | 它存在于编码器中，也存在于解码器中，但具有多种——我猜是—— |
| 611 | 01:19:27,960 - 01:19:38,360 | use cases. So the attention layer here aims at computing embeddings from the input sentence | 应用场景。因此，此处的注意力层旨在根据输入句子自身来计算其嵌入表示。 |
| 612 | 01:19:39,320 - 01:19:45,560 | as a function of themselves. And then the ones from the decoder, so the first one, the masked | 然后是解码器中的那些嵌入，即第一个、带掩码的 |
| 613 | 01:19:45,560 - 01:19:54,120 | self attention layer aims at expressing something as a function of everything that has been decoded | 自注意力层旨在将某事物表达为所有已解码内容的函数。 |
| 614 | 01:19:54,120 - 01:20:01,640 | so far. And the second one, the cross attention layer tries to express things as a function of | 到目前为止。而第二个——交叉注意力层，则试图将事物表达为输入中所见内容的函数。 |
| 615 | 01:20:01,720 - 01:20:12,600 | what has been seen in the inputs. So here, given that you are having direct links to different | 因此，此处由于你拥有指向不同部分的直接连接， |
| 616 | 01:20:12,600 - 01:20:21,320 | tokens, you don't have this sense of order, right? Because in the RNN, you were basically expressing | 词元（tokens），你并没有这种顺序感，对吧？因为在循环神经网络（RNN）中，你本质上是 |
| 617 | 01:20:21,320 - 01:20:27,240 | things, you know, one at a time. So you had some sense of the word order, but here you don't have | 逐个表达信息的。因此，你对词语顺序有一定感知；但在这里，你却失去了这种感知， |
| 618 | 01:20:27,800 - 01:20:33,640 | it because it's like a direct link, which is why you have position encodings, | 因为这是一种直接连接，这正是需要位置编码的原因。 |
| 619 | 01:20:34,440 - 01:20:41,640 | which are there to inform on the position of the word in the sequence. So we're not going | 这些用于标示该词在序列中的位置。 |
| 620 | 01:20:41,640 - 01:20:48,600 | to dig into that today, but I just want to call that out. So at a very high level, and we're going | 我们今天不会深入探讨这部分内容，但我想特别指出这一点。 |
| 621 | 01:20:48,600 - 01:20:55,560 | to see this in the detailed example, what we do is in order to translate a sentence from | 在非常宏观的层面上——我们将在详细示例中看到这一点——我们所做的，是为将一个句子从 |
| 622 | 01:20:55,560 - 01:21:01,080 | source language to target language, we're first going to tokenize the text, so you know, | 从源语言到目标语言的转换过程中，我们首先会对文本进行分词处理，也就是说， |
| 623 | 01:21:01,080 - 01:21:06,280 | dividing into arbitrary units, we're going to learn an embedding for these tokens. | 将其切分为若干任意单位，然后为这些词元学习对应的嵌入表示。 |
| 624 | 01:21:07,080 - 01:21:12,760 | So this is what the input embedding is about. Then we're going to add some encoding with respect | 这便是输入嵌入（input embedding）的含义。接着，我们将加入一些编码信息，以表征…… |
| 625 | 01:21:12,760 - 01:21:19,720 | to the position. We're not going to talk about it today, but just go to notes. And then we go to | 到该位置。我们今天不讨论它，而是直接进入笔记部分。然后我们进入 |
| 626 | 01:21:19,720 - 01:21:29,320 | the encoder. So the encoder tries to figure out how to express things as a function of other things | 编码器。编码器试图弄清楚如何将事物表示为其他事物的函数， |
| 627 | 01:21:29,320 - 01:21:36,760 | from the inputs. So it does that in the multi-head attention layer. And then it goes to a feed for | 这些其他事物来自输入。因此，它在多头注意力层中完成这一任务。接着进入前馈网络。 |
| 628 | 01:21:36,760 - 01:21:44,440 | all neural network, which is just a way to just project the vectors to just like have some more | 整个神经网络，本质上只是一种将向量进行投影的方法，以便获得更多的自由度来学习各种内容。 |
| 629 | 01:21:44,440 - 01:21:51,000 | degrees of freedom to learn things. And then once you have these representations from the inputs, | 然后，一旦你从输入中获得了这些表示， |
| 630 | 01:21:51,640 - 01:21:59,000 | you're then going to start your translation. So you start with the BOS token. And what you're | 你便开始执行翻译。因此，你首先输入起始标记（BOS token）。而你所要 |
| 631 | 01:21:59,000 - 01:22:05,880 | trying to do is figuring out what the next word is. So you're going to see, okay, what are the | 尝试完成的任务是预测下一个词。因此，你会看到：目前已被翻译的词中，哪些对当前翻译是有用的？ |
| 632 | 01:22:05,880 - 01:22:11,240 | words that were translated so far that are useful for a translation? So this is what the masked | 这正是掩码多头注意力层所执行的操作。接着，你还有另一层注意力机制，其作用在于…… |
| 633 | 01:22:11,880 - 01:22:17,800 | multi-head attention layer does. And then you have another attention layer, which is about | 关于…… |
| 634 | 01:22:18,520 - 01:22:25,640 | expressing things as a function of what was in the inputs, which is the cross attention | 将内容表达为输入内容的函数，即此处的交叉注意力层。 |
| 635 | 01:22:26,280 - 01:22:31,560 | layer over there. And then you have a feed for all neural network to again give some more degrees of | 然后，你有一个前馈神经网络，以再次提供更多的自由度。 |
| 636 | 01:22:31,560 - 01:22:39,480 | freedom. And at the end of the day, you have a vector that you then go through softmax. | 最终，你得到一个向量，再将其送入 Softmax 函数。 |
| 637 | 01:22:39,720 - 01:22:48,280 | And it just is a way for you to guess what is the next words. So you have a vector of size, | 这只是一种让你预测下一个词的方法。因此，你拥有一个大小为词汇表尺寸的向量。 |
| 638 | 01:22:48,280 - 01:22:55,720 | vocabulary size. And you're going to use these values to determine what is your next word. | 词汇表尺寸。你将利用这些值来确定你的下一个词。 |
| 639 | 01:22:59,000 - 01:23:02,600 | Easy, right? Any questions on this? | 很简单，对吧？关于这一点，大家有什么问题吗？ |
| 640 | 01:23:04,600 - 01:23:04,920 | Yeah. | 是的。 |
| 641 | 01:23:09,720 - 01:23:13,960 | All right. That's a great question. The question is, what does head mean? | 好的，这是个很好的问题。问题是：“head”是什么意思？ |
| 642 | 01:23:15,960 - 01:23:21,800 | So I guess I went too fast. I kind of ignored that part. But when you do the attention, | 所以我想我讲得太快了，某种程度上忽略了这一部分。但当你执行注意力机制时， |
| 643 | 01:23:21,800 - 01:23:30,280 | self-attention computation, you basically make queries interact with keys and then take the | 自注意力计算的基本过程是：让查询（query）与键（key）进行交互，然后获取对应的值（value）。 |
| 644 | 01:23:30,280 - 01:23:34,520 | corresponding value. But nothing prevents you from doing that several times. | 但没有任何限制阻止你重复执行这一操作多次。 |
| 645 | 01:23:35,320 - 01:23:43,880 | So the term head is given to the projection matrices that you use to obtain the query key and value. | 因此，“头”（head）这一术语指代的是用于生成查询、键和值的投影矩阵。 |
| 646 | 01:23:44,840 - 01:23:50,440 | And when you have several heads, what you're doing is you're allowing your model to learn | 当你拥有多个注意力头时，实际上是在让模型学习不同的投影。 |
| 647 | 01:23:50,440 - 01:23:57,880 | different projections. So it's basically an additional degree of freedom for your model to | 因此，这本质上为模型提供了额外的自由度， |
| 648 | 01:23:57,880 - 01:24:02,920 | learn different associations between your vectors. So it's a great question. | 使其能够学习向量之间不同的关联关系。这是一个非常好的问题。 |
| 649 | 01:24:03,640 - 01:24:12,120 | So typically, it will be noted lowercase h, number of heads. And this is what this corresponds to. | 因此，通常会记为小写字母 h，表示头数（head count）。这正是它所对应的含义。 |
| 650 | 01:24:13,720 - 01:24:19,960 | Does that answer your question? Cool. Very cool. | 这是否解答了你的疑问？很好。非常棒。 |
| 651 | 01:24:24,040 - 01:24:30,920 | Okay. We have a lot to discuss. But here I had a slide actually for this. So this is the | 好的。我们有很多内容需要讨论。但在这里，我实际上为此准备了一张幻灯片。因此，这是 |
| 652 | 01:24:31,000 - 01:24:35,160 | multi-head that you are mentioning. So we're basically running the self-attention | 你提到的多头机制。因此，我们本质上是并行地多次执行自注意力计算， |
| 653 | 01:24:35,160 - 01:24:39,800 | computation several times in parallel, again, with different projection matrices that | 同样使用模型所学习的不同投影矩阵， |
| 654 | 01:24:40,600 - 01:24:46,840 | the model learns. So in case you have a computer vision background, it is similar to | 因此，如果你具备计算机视觉背景，其原理与此类似。 |
| 655 | 01:24:48,760 - 01:24:57,640 | having multiple filters in your convolution. So it's very similar idea. But I guess it's different here. | 在卷积中使用多个滤波器。因此，这一思路非常相似。但我想此处有所不同。 |
| 656 | 01:25:01,720 - 01:25:12,440 | So the question is, are the projections different? So we're not typically not constraining things. | 因此问题是：这些投影是否不同？我们通常并不对参数施加约束。 |
| 657 | 01:25:13,320 - 01:25:19,720 | We're just letting the model learn. But in practice, it just tends to learn different ways of saying | 我们只是让模型自主学习。但在实际中，模型往往倾向于学习表达同一含义的不同方式。 |
| 658 | 01:25:19,720 - 01:25:25,160 | the same thing. So yeah, typically, there is no constraint. Of course, you have papers that dig | 同样的情况。所以是的，通常情况下，并没有任何限制。 |
| 659 | 01:25:25,160 - 01:25:30,120 | into how about if you change this, but typically, you don't have any constraint. | 当然，也有一些论文深入探讨了“如果更改这一部分会怎样”，但通常而言，你并不受任何限制。 |
| 660 | 01:25:34,200 - 01:25:43,560 | Cool. Great. I will just mention one trick, another trick that transformer | 很好，太棒了。我再提一个技巧，另一个关于Transformer的技巧。 |
| 661 | 01:25:44,440 - 01:25:51,080 | authors use. So it's called label smoothing. Who has heard of label smoothing? | 作者所采用的方法。因此它被称为标签平滑（label smoothing）。有谁听说过标签平滑？ |
| 662 | 01:25:51,480 - 01:26:02,360 | Okay. So one new thing here is in NLP, when you want to predict what comes next, | 好的。此处一个新概念是：在自然语言处理（NLP）中，当你想预测下一个词时， |
| 663 | 01:26:03,080 - 01:26:11,240 | there's speaking more than one way. Like when you say what a great day, what a great lecture, | 表达方式不止一种。例如，你可以说“多么美好的一天”，也可以说“多么精彩的讲座”。 |
| 664 | 01:26:11,240 - 01:26:17,480 | what a great book, what a great... There's always multiple choices. Like there's more than one way | 多么棒的一本书，多么棒的……总存在多种选择。例如，填补那个空缺的方式不止一种。 |
| 665 | 01:26:17,560 - 01:26:23,960 | of filling that gap. So label smoothing is a technique that tries to intuitively address that. | 因此，标签平滑（label smoothing）是一种旨在直观应对该问题的技术。 |
| 666 | 01:26:25,480 - 01:26:31,880 | And what it does is instead of saying, predict this word 100%, there's no other words. | 它的做法是：不强制模型以100%的概率预测某个词，也不排除其他词语的可能性。 |
| 667 | 01:26:33,640 - 01:26:38,440 | What it does is it says, okay, predict this word, but there's a chance it's not this word. | 其作用是：好的，预测这个词，但该词实际可能并非目标词。 |
| 668 | 01:26:40,200 - 01:26:45,480 | And in practice, what it does is it takes the one hot encoding and instead of saying it's | 实际上，它的做法是采用独热编码（one-hot encoding），但并非将其设为 |
| 669 | 01:26:45,480 - 01:26:53,080 | 100, that you need to predict, it says it's actually one minus epsilon and then epsilon over | 100%（即完全确定需预测的词），而是设为1减去ε，其余部分均分给ε |
| 670 | 01:26:53,080 - 01:27:05,720 | the minus one, I guess, is you're trying to predict. So in practice, it's a method that | 减一，我猜，是因为你在尝试进行预测。因此在实践中，这是一种 |
| 671 | 01:27:06,360 - 01:27:11,720 | tends to make your model be more unsure. Like it would be less sure about this prediction because | 往往会使模型变得更为不确定的方法。例如，模型会对该预测结果信心不足，因为 |
| 672 | 01:27:11,720 - 01:27:18,600 | you always tell it, okay, try to predict this, but actually it's possible it's not the correct value. | 你始终告诉它：“好，试着预测这个值”，但实际上该值可能并不正确。 |
| 673 | 01:27:19,320 - 01:27:27,080 | But in practice, the authors see that it tends to improve metrics like blue, which is a kind of | 但在实际应用中，作者发现该方法往往能提升BLEU等指标，而BLEU是翻译任务的一种代理评估指标。 |
| 674 | 01:27:27,080 - 01:27:34,840 | proxy metric for translation tasks. So yeah, I think this method is like pretty general for NLP. | 因此，是的，我认为这种方法在自然语言处理（NLP）领域具有相当广泛的适用性。 |
| 675 | 01:27:34,920 - 01:27:43,000 | So yeah, it's a good one to know. And with that, I think there's about 20-ish minutes left. So | 所以，是的，这是值得掌握的一种方法。此外，我想目前还剩下大约20分钟。 |
| 676 | 01:27:43,000 - 01:27:49,720 | Sherwin is going to walk you through an end-to-end example. And with that, you... | 谢尔温将为您完整演示一个端到端的示例。接着，您…… |
| 677 | 01:27:50,600 - 01:27:52,600 | Yeah. | 是的。 |
| 678 | 01:27:57,320 - 01:28:06,840 | The loo... Oh, you? So I guess here you can think of this as something, I guess some quantity. It's | 这个……哦，您？所以我想，此处您可以将其理解为某种东西，我猜是一种数量。它 |
| 679 | 01:28:06,840 - 01:28:14,440 | not defined. So some quantity. And yeah, the delta is like the one hot, if you want. | 未定义。因此是某个量。没错，这个 delta 就类似于独热编码（one-hot），如果你愿意这么理解的话。 |
| 680 | 01:28:15,240 - 01:28:22,360 | Yeah. Something like this. Yeah, it can also be a constant. Yeah. Yeah. | 没错。类似这样。没错，它也可以是一个常数。没错，没错。 |
| 681 | 01:28:32,440 - 01:28:39,240 | So question is, is there a relation with exploring exploits? It's an interesting one. | 所以问题是：这与探索漏洞（exploring exploits）是否存在关联？这是一个有趣的问题。 |
| 682 | 01:28:39,320 - 01:28:44,840 | So why would softmask give it for free, by the way? | 那么，顺便问一下，Softmask 为何要免费提供它？ |
| 683 | 01:28:48,760 - 01:28:56,200 | Right. But I guess it was still... So I guess at the end of the day, what you're trying to do | 没错。但我猜它当时仍然……所以，归根结底，您试图做的 |
| 684 | 01:28:56,200 - 01:29:01,880 | is to compare your prediction with respect to the label. So I guess the question here is, | 是将您的预测结果与真实标签进行比较。因此，此处的问题在于， |
| 685 | 01:29:01,880 - 01:29:08,200 | do you want to compare with 1, 0, 0, 0? Or do you want to compare with something that is not 1, | 你想与 1、0、0、0 进行比较吗？还是想与非 1 的某个值进行比较？ |
| 686 | 01:29:08,200 - 01:29:11,480 | 0, 0? So I guess to softmask does not allow you to do that. | 0、0？因此，我推测软掩码（softmask）并不支持这种操作。 |
| 687 | 01:29:14,120 - 01:29:17,960 | Exactly. Yes. So I'm not sure if this was super clear, but this is actually the label. So | 没错。是的。所以我不确定之前是否已讲得非常清楚，但这个实际上就是标签。 |
| 688 | 01:29:18,840 - 01:29:24,600 | what we're trying to predict is not 1, 0, 0, but we change the label in a way that makes the model | 我们试图预测的并非 1、0、0，而是以某种方式调整标签，从而使模型 |
| 689 | 01:29:26,360 - 01:29:33,160 | I guess predict something as less sure, I guess. Cool. Thanks. And with that, yeah, Sherwin. | 我想，让模型预测结果时显得不那么确定，我想是这样。很好，谢谢！接着，是的，谢尔温。 |
| 690 | 01:29:34,120 - 01:29:39,880 | Okay. Great. Thank you, I've seen. And yes, so we saw basically how the transformer worked. | 好的，太好了。谢谢，我已了解。是的，因此我们基本上看到了 Transformer 的工作原理。 |
| 691 | 01:29:39,880 - 01:29:44,200 | And now we're going to piece it all together with one specific example. | 现在，我们将通过一个具体示例将所有内容整合起来。 |
| 692 | 01:29:46,200 - 01:29:52,200 | Okay. Great. So let's take our favorite example again. So acute teddy bear is reading, and then | 好的，太棒了。那么我们再次采用我们最熟悉的示例：一只急性子的泰迪熊正在阅读，然后 |
| 693 | 01:29:52,200 - 01:29:59,720 | we'll go all together through each step. So first we start with tokenization. | 我们将一起逐步完成每个步骤。首先，我们从分词（tokenization）开始。 |
| 694 | 01:30:00,120 - 01:30:07,240 | So as we said, we can use any arbitrary decomposition to decompose this into tokens. | 因此，正如我们之前所说，我们可以采用任意的分解方式将该文本拆分为词元（tokens）。 |
| 695 | 01:30:08,600 - 01:30:15,640 | And then as someone mentioned, you need to have some way to indicate the start and the end of a | 然后，正如有人提到的，你需要某种方式来标示一个序列的起始和结束。 |
| 696 | 01:30:15,640 - 01:30:21,160 | sequence. So typically this is done with the BOS and EOS tokens. So you add them. | 通常，这通过起始符（BOS）和结束符（EOS）这两个特殊词元来实现，因此你需要添加它们。 |
| 697 | 01:30:24,040 - 01:30:28,040 | Okay. So now let's focus on the composition of each token representation. | 好的。现在我们来聚焦于每个词元表示的构成。 |
| 698 | 01:30:28,360 - 01:30:35,080 | So you have its embedding that is learned. And then as I've mentioned, in order to have an idea of | 每个词元都有其通过学习获得的嵌入向量。此外，如我之前所提到的，为了了解 |
| 699 | 01:30:35,080 - 01:30:40,520 | what is the position of the words or the token, I should say, as part of the sequence, you have | 词语（更准确地说，是词元）在序列中的位置，你需要 |
| 700 | 01:30:40,520 - 01:30:47,240 | some added information that is in the form of a position embedding. And here the original paper | 一些以位置嵌入形式添加的信息。此处原始论文 |
| 701 | 01:30:47,960 - 01:30:55,560 | uses the convention of some signs and cosines that it adds additively to the representation. | 采用了一种正弦与余弦函数的约定，将其以加性方式叠加到表征上。 |
| 702 | 01:30:55,640 - 01:31:02,920 | So it's like an element-wise addition. Okay. Great. So now you have the position aware | 因此这是一种逐元素相加。好的。很好。现在你已获得具备位置感知能力的 |
| 703 | 01:31:02,920 - 01:31:10,440 | embedding for your token. And you repeat that for each of your tokens. Okay. So now you can see | 为你每个词元生成嵌入向量。然后对每个词元重复此操作。好的。现在你可以看到 |
| 704 | 01:31:11,080 - 01:31:17,000 | all of these embeddings in the format of a matrix, which is of size D model, which is the | 所有这些嵌入向量以矩阵形式呈现，其尺寸为 D_model（即嵌入向量的维度大小）。 |
| 705 | 01:31:17,000 - 01:31:22,120 | size of your embeddings. And then the other dimension is the length of the sequence. | 另一维则是序列的长度。 |
| 706 | 01:31:22,280 - 01:31:35,240 | So typically N. So that makes sense so far. Any questions on the inputs? Okay. Great. | 因此，通常为 N。到目前为止，这很合理。关于输入部分，大家有问题吗？好的，很好。 |
| 707 | 01:31:36,120 - 01:31:43,000 | So now we will send this representation through the encoder. Okay. So as I've said, | 接下来，我们将把这一表示送入编码器。好的。如前所述， |
| 708 | 01:31:43,000 - 01:31:49,160 | you have this concept of self-attention. And the way you perform self-attention is that you take | 你有“自注意力”这一概念。执行自注意力的方式是：首先取 |
| 709 | 01:31:49,880 - 01:31:59,960 | this input and project it on three spaces. So you project it to the space WQ, you get queries. | 该输入被投影到三个空间中。因此，将其投影到空间 WQ 中，便得到查询（queries）。 |
| 710 | 01:32:00,600 - 01:32:07,560 | You project the same embeddings into space WK, you get keys. And you do the same for values, | 将相同的嵌入向量投影到空间 WK 中，便得到键（keys）。对值（values）也执行相同操作， |
| 711 | 01:32:07,560 - 01:32:15,960 | you get your values. And then WQ, WK, and WV are learned by the model. They're basically projection | 从而得到对应的值（values）。随后，WQ、WK 和 WV 由模型学习获得。它们本质上是线性投影矩阵。 |
| 712 | 01:32:15,960 - 01:32:26,120 | matrices. So far so good. Okay. So now with all of that in mind, you can apply the formula that | 矩阵。目前一切顺利。好的。那么，现在在牢记上述所有内容的前提下，你可以应用阿夫欣（Afshin）提到的公式，即自注意力公式：softmax(QKᵀ/√Dₖ) × V，该公式将由此生成另一个矩阵。 |
| 713 | 01:32:26,120 - 01:32:32,760 | Afshin mentioned, that is the self-attention formula, which is softmax of QK transpose over | 阿夫欣（Afshin）提到的公式，即自注意力公式：softmax(QKᵀ/√Dₖ) × V。 |
| 714 | 01:32:32,760 - 01:32:39,080 | square root of DK times V, which gives you another matrix out of all of this. | √Dₖ 乘以 V，由此得到一个全新的矩阵。 |
| 715 | 01:32:39,080 - 01:32:47,320 | So that's the first step. Now let's pause for a second and look at how this computation is done | 这就是第一步。现在我们稍作停顿，来观察这一计算在实际中是如何进行的， |
| 716 | 01:32:47,320 - 01:32:56,360 | in practice and what every step means. So let's look at Q. When you compute Q, | 以及每一步的具体含义。我们先来看 Q。当你计算 Q 时， |
| 717 | 01:32:56,360 - 01:33:01,720 | that basically you project your embeddings into that space. What do you obtain? You obtain a | 本质上是将你的嵌入向量投影到该空间中。你得到的是什么？你得到的是一个 |
| 718 | 01:33:01,720 - 01:33:10,600 | matrix where each row represents a given query. When you say K transpose, it's basically the | 一个矩阵，其中每一行代表一个给定的查询。 |
| 719 | 01:33:10,600 - 01:33:17,640 | same kind of matrix, but transposed where each column represents the key representation of each | 当你提到 K 的转置时，本质上是同类型的矩阵，但经过了转置，其中每一列代表每个词元的键表示。 |
| 720 | 01:33:17,640 - 01:33:27,400 | token. Now let's mix them together with the matrix multiplication. So when you multiply each of them, | 现在让我们通过矩阵乘法将它们结合起来。因此，当你对它们逐一相乘时， |
| 721 | 01:33:28,280 - 01:33:34,360 | you see that each row represents the projection of the query over each key. | 你注意到，每一行都表示查询（query）在各个键（key）上的投影。 |
| 722 | 01:33:36,600 - 01:33:45,080 | Such that when you take the matrix multiplication and get the softmax of all of this, you get a | 因此，当你执行矩阵乘法并对全部结果取 softmax 时，便得到每个查询在所有键上的投影所构成的概率分布。 |
| 723 | 01:33:45,080 - 01:33:52,920 | probability distribution of the projection of the query over keys for each query. Each line will have | 每一行都将包含 |
| 724 | 01:33:52,920 - 01:34:01,080 | this. I don't know if anyone asked the question regarding why do we scale by square root of | 这一点。我不确定是否有人问过：我们为何要除以 DK 的平方根？ |
| 725 | 01:34:01,080 - 01:34:08,920 | DK. So it could be DK as well because matrix multiplication, like the dot product here, | 所以也可能是 DK，因为矩阵乘法（例如此处的点积运算）， |
| 726 | 01:34:08,920 - 01:34:15,560 | enforces the fact that DK equals DK. And basically what you see is that these dot products, | 本身就要求 DK 等于 DK。而你实际看到的是，这些点积运算， |
| 727 | 01:34:16,200 - 01:34:21,480 | as the dimension of key and queries grows, it will tend to grow as well. So you want to normalize | 随着键（key）和查询（query）维度的增加，该值也会随之增大。因此，你需要对这些点积进行归一化。 |
| 728 | 01:34:22,440 - 01:34:27,960 | these dot products. And this is why you divide by square root of the dimension of keys. | 这就是为何要除以键（key）维度的平方根。 |
| 729 | 01:34:30,520 - 01:34:36,440 | Okay, great. And then now you have your softmax of all of this. And then you multiply it with the | 好的，很好。接着，你对上述全部内容应用 softmax 函数，然后将其与 |
| 730 | 01:34:36,440 - 01:34:46,680 | matrix V. And this is what I've seen explained as having the query projected on the space of keys | 矩阵 V。我所见到的解释是：将查询（query）投影到键（key）的空间中， |
| 731 | 01:34:47,240 - 01:34:53,000 | and then multiply it by the corresponding value. So the value is the representation of the corresponding | 然后将其与对应的价值（value）相乘。因此，该价值即为我们所投影的对应键的表征。 |
| 732 | 01:34:53,880 - 01:35:00,680 | key that we project on. So you end up with the weight sum of values for each query. | 最终，每个查询都得到一个加权后的价值总和。 |
| 733 | 01:35:03,640 - 01:35:06,680 | Okay, great. Does that make sense so far? | 好的，很好。到目前为止，这讲得通吗？ |
| 734 | 01:35:07,240 - 01:35:18,520 | Okay, awesome. And someone asked, you know, what is the multi-head stuff? So you are right. It's | 好的，太棒了。有人提问：你知道“多头机制”是什么吗？所以你说得对，它 |
| 735 | 01:35:18,520 - 01:35:25,640 | not just single one, one time that it's done is actually done each time. And what you obtain is | 并非仅执行一次，而是每次都会执行。你最终得到的是 |
| 736 | 01:35:25,640 - 01:35:33,480 | like all of that is done in parallel. And at the end, you obtain each such matrices. And you | 上述所有操作均并行执行。最终，你将得到每个这样的矩阵。 |
| 737 | 01:35:33,480 - 01:35:40,200 | concatenate them with respect to the columns. And at the end of this, you have another projection | 然后，你按列将它们拼接起来。在此过程结束时，你将获得另一个投影矩阵，称为WO， |
| 738 | 01:35:40,200 - 01:35:47,720 | matrix that you call WO that will project all of these back to the original dimension of embeddings. | 该矩阵会将所有这些结果重新投影回嵌入向量的原始维度。 |
| 739 | 01:35:49,480 - 01:35:57,000 | So it's a way for a network to basically have a dimension invariance way to bless you, to go from | 因此，这是一种网络实现基本维度不变性的方法，从而赋予你能力，使你能够 |
| 740 | 01:35:57,960 - 01:36:00,520 | like the original dimension back to the original one. | 从原始维度返回至原始维度。 |
| 741 | 01:36:03,080 - 01:36:05,720 | Any questions? Yep. | 有问题吗？是的。 |
| 742 | 01:36:15,720 - 01:36:21,000 | So the question is regarding age, is it possible to get the same result each time? And if you | 因此问题涉及年龄：每次都能得到相同的结果吗？而且，如果你 |
| 743 | 01:36:21,000 - 01:36:25,080 | concatenate the same thing, you know, will it be helpful? Did I get the question right? | 重复拼接相同的内容，这会有帮助吗？我理解的问题对吗？ |
| 744 | 01:36:27,880 - 01:36:33,960 | So what makes it different? So it's the magic of gradient descent. So the network has an objective | 那么，是什么导致了差异？答案在于梯度下降的奥妙。该网络具有一个目标 |
| 745 | 01:36:33,960 - 01:36:39,640 | function at the end, it has degrees of freedom. Its incentive is to build the representation that | 位于末尾的函数具有自由度。其目标是构建一种表征，以 |
| 746 | 01:36:39,640 - 01:36:45,240 | will be helpful to learn the next word. So it doesn't have an incentive to copy the same thing or do | 有助于预测下一个词。因此，它没有动力去复制相同内容或采用 |
| 747 | 01:36:45,240 - 01:36:51,480 | the same mechanism. And this is why in practice, you see the model converge towards building | 相同机制。正因如此，在实际应用中，你观察到模型会收敛于构建 |
| 748 | 01:36:51,480 - 01:36:57,000 | different representations that it can then concatenate and then project into something useful. | 不同的表示形式，随后可将其拼接起来，再投影为某种有用的内容。 |
| 749 | 01:36:57,000 - 01:37:02,280 | So what makes it such that you don't have the same thing? Nothing. Like you don't have any | 那么，是什么使得你不会得到完全相同的结果呢？什么也没有。也就是说，你并未施加任何 |
| 750 | 01:37:02,280 - 01:37:09,880 | constraints. But the nature of the learning that you let the model have makes it do so in practice. | 约束条件。但你允许模型采用的学习方式，使其在实际中自然实现了这一效果。 |
| 751 | 01:37:14,280 - 01:37:15,160 | Any other questions? | 还有其他问题吗？ |
| 752 | 01:37:15,880 - 01:37:23,160 | Yeah. And that is a great question. I mean, it's like typically gradient descent does wonders. | 是的，这是个非常好的问题。我的意思是，通常梯度下降效果极佳。 |
| 753 | 01:37:25,560 - 01:37:33,560 | Okay. Great. So now that we have gone through the self-attention layer, you have another component | 好的，太棒了。现在我们已经讲解完自注意力层，接下来还有另一个组件 |
| 754 | 01:37:33,560 - 01:37:39,080 | that is the FFM. And I think there was a question just here regarding how to choose the dimension of | 这就是FFM（因子分解机）。我想刚才这里有人提问，关于如何选择隐层的维度，以匹配输入和输出。 |
| 755 | 01:37:39,080 - 01:37:43,720 | the hidden layer with respect to the input and outputs. So when I've seen mentioned word to vex, | 所以，当我看到提到“词嵌入”（word embedding）时， |
| 756 | 01:37:44,280 - 01:37:50,600 | typically you have a smaller dimension than the input and outputs. But here, actually, the hidden | 通常其维度小于输入和输出的维度。但在此处，实际上隐层的维度 |
| 757 | 01:37:50,600 - 01:37:57,000 | layer is of a bigger dimension than input and outputs. And the rationale for that is that you | 该层的维度大于输入和输出的维度。其原理在于，你需要为模型提供足够的自由度，以学习到有用的表征。 |
| 758 | 01:37:57,000 - 01:38:03,560 | want to have enough degrees of freedom for the model to learn useful representations. So it's a | 因此，这是一种使所学特征更加复杂化的方法。 |
| 759 | 01:38:03,560 - 01:38:13,560 | way to complexify the features that you learn. And just into. Okay. Great. And you don't have just | 并且仅此而已。好的，很好。而且你并不仅仅 |
| 760 | 01:38:13,640 - 01:38:20,680 | one encoder module. You have actually N of them, big N in the original paper. And at the end of all | 一个编码器模块。实际上，原始论文中采用了 N 个这样的模块，且 N 值很大。 |
| 761 | 01:38:20,680 - 01:38:29,480 | of this, you have an encoded context to where set of embeddings. And then each of these set of | 经过全部这些模块后，最终得到一个编码后的上下文，即一组嵌入向量。 |
| 762 | 01:38:29,480 - 01:38:36,680 | encoded embeddings will be those that will be fed to the N decoders. So you have like a stacked | 这些编码后的嵌入向量中的每一个，都将被输入至 N 个解码器中。因此，整体结构类似于堆叠式架构。 |
| 763 | 01:38:37,000 - 01:38:44,840 | like succession of N encoders, you have a stacked succession of N decoders. And the last | 就像由 N 个编码器依次堆叠而成一样，解码器也是由 N 个解码器依次堆叠而成。而最后 |
| 764 | 01:38:44,840 - 01:38:50,040 | representation of the encoder is what we feed to the cross attention of each decoder. | 编码器的输出表示，正是我们输入到每个解码器交叉注意力机制中的内容。 |
| 765 | 01:38:54,280 - 01:39:01,320 | So yeah, we're going to see that more in detail. So how do we even start the decoding process? | 因此，是的，我们稍后会更详细地讲解这一点。那么，我们究竟如何启动解码过程呢？ |
| 766 | 01:39:01,320 - 01:39:06,760 | So you start with the BOS token, basically saying to the model, you know, hey, we need to predict | 因此，你首先输入起始标记（BOS token），本质上是告诉模型：“嘿，我们需要预测下一个词，我们开始吧。” |
| 767 | 01:39:06,760 - 01:39:13,640 | the next word, you know, let's start. So what happens to the BOS token at the very beginning? | 那么，在最开始时，这个起始标记（BOS token）会发生什么？ |
| 768 | 01:39:14,200 - 01:39:19,960 | So you feed it to the decoder and then similarly as before for the encoder, you have a self attention | 你将它输入解码器，然后与编码器类似，解码器中也会进行自注意力（self-attention）计算。 |
| 769 | 01:39:19,960 - 01:39:29,160 | layer. And as I've mentioned, the self attention layer is causal. So the attention will be done | 层。正如我之前提到的，自注意力层具有因果性（causal），因此注意力计算仅作用于当前词元及其之前的词元。 |
| 770 | 01:39:29,160 - 01:39:36,280 | on the same token and the tokens that precede it. So on this first BOS token, you don't see a difference | 因此，对于这个首个BOS词元，你不会看到任何差异， |
| 771 | 01:39:36,280 - 01:39:42,040 | because it will just attend to itself. But when you have other tokens that you want to decode, | 因为它只会关注自身。但当你需要解码其他词元时， |
| 772 | 01:39:42,680 - 01:39:46,920 | you will have this difference in where you attend with respect to the encoder. | 你将在相对于编码器的注意力位置上存在这一差异。 |
| 773 | 01:39:48,760 - 01:39:54,040 | Okay, great goes through the self attention layer. And then you have what I mentioned to be | 好的，很好，它会通过自注意力层。然后，如我之前所提到的， |
| 774 | 01:39:54,760 - 01:40:03,400 | the cross attention that takes as keys and values these encoded embeddings as inputs. | 你将进入交叉注意力机制，该机制以这些编码后的嵌入向量作为键（keys）和值（values）输入。 |
| 775 | 01:40:04,520 - 01:40:09,640 | And then the queries are those of the that come out of the self attention layer. | 然后，这些查询向量来自自注意力层的输出。 |
| 776 | 01:40:12,280 - 01:40:17,640 | Okay, great. And then once you do this cross attention, you have just like in the encoder, | 好的，很好。接着，在执行这种交叉注意力之后，你就会像编码器中一样， |
| 777 | 01:40:18,280 - 01:40:23,720 | an FFN components that's a main store representation richer. Was there a question there? | 拥有一个前馈神经网络（FFN）组件，从而生成更丰富的主存储表示。刚才那里有个问题吗？ |
| 778 | 01:40:24,600 - 01:40:33,240 | No. And then at the very end, so you do that all of that end times. And at the very end of the | 不是。然后在最后阶段，你需要对所有这些结束时间执行该操作。而在解码过程的 |
| 779 | 01:40:33,240 - 01:40:40,360 | decoding process, you have a linear projection and a softmax layer to turn the prediction of the | 最终阶段，你需通过一个线性投影层和一个Softmax层，将下一个词的预测结果 |
| 780 | 01:40:40,360 - 01:40:47,720 | next word into a probability distribution over the vocabulary. Okay, great. So we saw how to do | 转换为覆盖整个词表的概率分布。好的，非常棒。因此，我们了解了如何实现 |
| 781 | 01:40:47,720 - 01:40:55,960 | that for the next word here. And basically, you do that again and again. So you have found your | 用于此处下一个词的预测。基本上，你需反复执行这一操作。于是，你就找到了自己的 |
| 782 | 01:40:55,960 - 01:41:03,800 | next token. And then which is like one whole one hot, basically, including of what you want. | 下一个词元（token）。它本质上是一个完整的独热（one-hot）向量，其中已包含你所需的内容。 |
| 783 | 01:41:03,800 - 01:41:09,080 | And then you take that embedding and then put it back in the decoder and continue this process. | 接着，你取该嵌入向量，并将其重新输入解码器，继续这一过程。 |
| 784 | 01:41:10,360 - 01:41:11,320 | And when do you stop? | 那你何时停止？ |
| 785 | 01:41:11,320 - 01:41:20,440 | So question for you all. When you hit the EOS token. Yeah. Yeah, exactly. | 所以，向各位提一个问题：当你遇到 EOS 标记时。是的。没错，正是如此。 |
| 786 | 01:41:23,080 - 01:41:29,320 | Okay, great. And with this process, it's basically how the authors of this original | 好的，很好。通过这一过程，基本上就体现了该原始论文作者所采用的方法。 |
| 787 | 01:41:30,440 - 01:41:35,720 | like landmark paper did machine translation. So this is typically the use case that was presented. | 就像里程碑式论文所做的一样，用于机器翻译。因此，这通常是所展示的典型用例。 |
| 788 | 01:41:38,040 - 01:41:38,680 | Any questions? | 有问题吗？ |
| 789 | 01:41:41,320 - 01:41:53,720 | Okay, awesome. And with that, thank you for your attention. | 好的，太棒了。就此，感谢大家的关注。 |

---

## 🎬 中文配音文本

很好。大家好，欢迎来到CME 295课程：Transformer与大语言模型。
我叫阿夫辛，将与坐在后排的谢尔温共同讲授本课程。
开始之前，我先简单介绍一下我们自己。我们是双胞胎兄弟，实际上
拥有类似的成长背景。因此，我们俩都曾就读于法国一所名为
巴黎圣保罗中学的学校，之后便各自走上不同道路。就我而言，我去了麻省理工学院（MIT），而谢尔温则
前往斯坦福大学攻读计算与数学工程（CME）硕士项目。此后，我想我们的行业背景是
也非常相似。因此，我首先加入了优步（Uber），随后谢尔温（Sherwin）也加入了优步；
接着谢尔温离职去了谷歌（Google），我也加入了谷歌。而最近，我加入了网飞（Netflix），谢尔温
也同样加入了网飞，我们一直在从事大语言模型的相关工作。所以是的，我想我们确实有
例如具备技术背景，且主要面向大语言模型（LLM）。
自2020年起，谢尔温和我一直专注于自然语言处理（NLP），并开设了这门课程，
以年度工作坊的形式进行。因此，该课程分别于2021年、2022年、2023年和2024年举办。
子代GPD于2022年问世，随即引发了人们对大语言模型（LLM）的极大兴趣。因此，实际上
我们正是在去年春季首次将本课程作为斯坦福大学课程开设，现命名为CME295。
这是该课程的第二期。那么，您可从本课程中期待哪些内容呢？首先，
大型语言模型（LLM）如今几乎无处不在。我想，我们在此的目标有两方面。第一个目标是
了解支撑这一切运行的底层机制。我们将学习
“Transformer”模型，即支撑这一切运行的基础架构。第二个目标则是
关键在于了解这些大语言模型（LLM）是如何训练的，以及它们被应用于哪些领域。
因此，如果你仍在犹豫这门课程是否适合你，我想说，这门课程非常适合对这一领域普遍感兴趣的人，
无论你是想将其作为自己的职业方向，还是出于其他原因。
职业目标：如果你希望成为一名研究人员或机器学习科学家，或者
开发一个在某种程度上依赖大语言模型（LLM）的个人项目，那么至少需要了解
其局限性，即哪些方法有效、哪些无效。又或者，假设你从事的是其他领域
你只想了解整个AI、JNAI及大语言模型（LLM）的运作原理，以及如何将其应用于你的领域。
好的，那么就先决条件而言，我建议至少应具备一些机器学习（ML）基础知识，例如基本了解模型如何训练、什么是神经网络等。

还包括线性代数的一些基础知识，例如矩阵如何相乘。
但即使你在这些领域仅具备初步的、正在发展的能力，我想也完全没问题，
我们仍会在此为你提供帮助。我想这便是理想的先修知识要求。
很好，接下来仍讨论课程安排事宜：本课程每周五举行，
时间为下午3:30至5:20，地点就在这里。
本课程计两个学分，你可以选择以成绩（字母等级）或学分（非学分制）方式修读。
因此，从课程安排中您就能看出，我们基本上正在录制本节课，
如果您因某种原因无法在当前时段参加，我们将确保将录播视频
于今晚（即每周五晚上）或周六提供给大家。
因此，就成绩评定而言，本季度我们将安排两次考试，
其中一次为期中考试，将于我们的第五次课举行，即10月24日。
另一次为期末考试，将于12月8日当周举行。
因此日期尚未确定，我们后续会通知您。
好的，每次讲座结束后，我们都会将幻灯片和录播视频上传至网站，
如果您感兴趣， syllabus（课程大纲）也已放在网站上，供您提前了解相关内容。
我们将讨论哪些主题？本课程的教材是《超级学习指南》。
《Transformer与大语言模型》（LMS），我们这里有一本，供你们随时查阅。
因此，没错，本课程涉及的许多概念实际上都会在该书中出现。
因此，我认为这也是一个有助于跟进本课程的方法。
此外，我们还制作了一种极为简短精炼的课堂内容摘要，我们称之为
“VIP速查表”，该资料已上传至GitHub，若您感兴趣可随时查阅。
目前也已翻译成多种语言。
顺便说一句，如果您的语言尚未包含在内，请告诉我们，我们很乐意与您共同推进该语言版本的翻译工作。
好的，很好。我认为这是物流部分的最后一项内容，接下来是关于公告事项的说明：
我们将在Canvas平台上发布相关资料。如果您有任何问题，当然可以随时联系我们，
此外，Canvas上还有一个名为“EDD”的标签页，我相信您对此应该很熟悉。
您只需点击该标签页，直接发布您的问题，随后谢尔文和我将予以回复。
是的，我想联系我们的方法就是这个邮件列表，或者干脆……
你知道，我们只有两个人，所以直接发邮件就好。
好的，关于后勤安排，目前大家有什么问题吗？另外，我忘了提一件事
既然我们正在录制本节课，
我想，如果你提出问题，观众可能不太清楚你问的是什么，
所以我会尽量重复一遍你的问题。听起来可能有点奇怪，但确实如此，
尽量别忘记。不过，是的，那么到目前为止，关于后勤安排大家有什么问题吗？
是的。
问题是考试中是否包含编程部分，答案是否定的。
因此，考试将完全聚焦于我们在课堂上讲解的概念，实际上它并非旨在
为难你们。所以，我想只要你们跟上课程进度，熟悉课件内容，
并掌握我们所讲授的概念，就应当没有问题。是的。
哦，对了，问题是：如果你被列入候补名单，该怎么办？据我经验来看，
很多人会最终确定自己的课表，有些人会退课，有些则不会。
如果你仍处于候补名单上，请务必来和我们沟通。不过我很有信心，
你知道，一切都会顺利的，因为目前等候名单上只有六个人。
所以是的，一切应该都没问题。很好。是的。
它们将发布在网站上，我们也会确保同步上传至Canvas平台。
是的。所以问题是幻灯片放在哪里，它们已上传至网站。很好，是的。
接下来的问题是关于考试安排。是的，没有作业。
因此，50%的成绩来自期中考试，50%来自期末考试，且没有其他评分项，也就是说，没有其他权重。
尤其是，我的意思是，如果这张幻灯片与某些内容存在冲突，
请记住，我们正在录制本次会议。因此，若您无法出席，也完全没问题，
比如说，嗯……抱歉。
哦，问题是期末考试只涵盖课程的后半部分内容吗？
还没有——我们尚未出好考卷，但我觉得这是我们在考虑的事情。
所以是的，期末考试很可能只涉及后半部分，即大约一半的主题内容。
很好。好的。简而言之，期中考试占50%，期末考试占50%，
没错，这是一门很有趣的课程。很好。那么，接下来我就慢慢开始上课。
还有一点我想提一下：每次我们讨论某个话题时，
您会在幻灯片底部看到一个资料来源标注。其主要用途有二：首先，
用于标明我们所引用内容的出处；其次，也方便您在感兴趣时进一步深入查阅相关资料，
因为我们每周仅有约两小时的学习时间。
我们将有九到十周的时间。因此，时间远远不够，你知道的，根本不足以覆盖全部内容。
第二个免责声明是：你们会发现该领域充斥着各种缩写词。
所以，当我刚开始时，自己也完全被这些缩写词吓到了，但希望到课程结束时
本课程中，您将对这些缩写的含义形成一种心理映射，明确它们各自所对应的含义。
因此，是的，如果您在课程结束时已建立起这种心理映射，那么
我们就知道自己做得很好了。那么，言归正传，我们这就开始。我想，我们将从最基础的内容入手。
高层次而言，因为我理所当然地认为，我们大概是从零开始。接下来我们将
普遍性地探讨自然语言处理（NLP）。因此，NLP 将是我们第一个缩写词。NLP 代表
自然语言处理。它是一个专注于文本处理的领域，即对文本进行操作，仅
使用文本进行计算。从非常宏观的层面来看，基本上可将自然语言处理（NLP）任务分为三类。
这三类可形象地称为“三大类别”。第一类是我们所称的分类任务。我们以一段输入文本作为
输入，目标则是预测某个结果。例如，你有一条电影评论，
你需要预测情感是正面、负面还是中性。这就是一个例子。
你还可以进行意图识别，即仅需判断说话人（例如）想做什么。
比如，假设你说：“我想为明天设置一个闹钟。”那么此处的意图就是
是创建一个警报，同时也用于检测语言。例如，如果您用法语书写，您希望
检测出该文本为法语。主题建模。第二类是我们所称的多分类。
此时，我们仍以文本作为输入，但这次预测的结果不止一项。
因此，该类别中也包含若干项任务。其中一项非常流行的任务被称为
命名实体识别（简称NER）。该任务的作用是：针对一段输入文本，
我们需对某些特定词语进行标注，例如识别某词是否为某一类实体。
是一个地点、时间等。此外，您还有一些其他任务，这些任务在语言学方面稍多一些。
我认为目前这类任务的关注度已有所下降，但我想大约十年前，
这类任务曾是人们深入研究的重点之一。例如词性标注，即对词语进行词性分类。
判定某个词是名词、动词等，或执行一些与句法分析相关的任务，例如依存句法分析
或成分句法分析。接着是最后一个类别，即生成类任务，近年来非常流行，
也就是以文本为输入，同时以文本为输出。
此处的长度可以是可变的，意味着你事先无法确定输出文本的长度。
因此，此处包含多项任务。例如，机器翻译任务，
比如将英文文本翻译为德文，或进行德语问答任务。
通常，您所使用的 ChatGPT、Gemini 等系统，您知道的，就是这类系统。
您提出一个问题，然后获得一个回答。此外，您还有其他任务，例如摘要生成，
比如说，您想对一篇文章进行摘要，或者仅需生成某些内容。因此，这类任务可以是
生成代码、创作诗歌，还可以做很多事情。很酷。那么接下来我们要做的
是逐一介绍这些任务，以说明人们通常如何处理它们。
因此，我们将从第一个类别开始，即分类任务。
接下来，我们将以情感抽取任务为例来说明这一点。
假设我们有一个句子：“这只泰迪熊太可爱了”，我们希望模型能预测出，
您知道，该句表达的是正面情感。但通常情况下，您会使用的是，您知道，
与情感抽取相关的数据集。因此，我提到了电影评论。这就是
IMDB影评，但你还可以获得产品评论，例如亚马逊评论，或者你知道的推文。
现在我猜它已更名为X。因此是X平台上的帖子。而评估此类输出的方法则是通过
通常采用传统的分类评估指标。例如准确率（accuracy），即你所知道的——
你正确预测的观测样本所占的百分比。
但还有两个关键指标，我仅作简要回顾，不确定是否所有人都了解
关于它们。其中第一个指标是精确率（Precision），即你在所有预测为正类的样本中，有多少预测是正确的。
第二个指标是召回率（Recall），即在所有真实标签为正类的样本中，
你正确预测为正类的样本占多少比例？此外，还有一个名为
F1分数，它本质上是精确率和召回率的调和平均值，从而为你提供一个单一数值。
因此，你现在可能会疑惑：为什么需要这么多评估指标？简短的回答是，
有时你的任务和数据集中各类别样本数量极不平衡。例如，
你的数据集中可能有99%的样本属于正类标签，而仅有1%的样本属于
负类。因此，在这种情况下，若采用准确率（accuracy）这类指标，可能会产生严重误导。因为
如果你构建一个模型，始终将所有样本预测为多数类，那么该模型的准确率会非常高
分类器，但实际情况并非如此。因此，精确率和召回率才真正发挥作用。
这就是第一类任务。好的，现在我们进入自然语言处理任务的第二类。即
多分类任务。在此类任务中，你输入一段文本，并预测多个结果。
我们以命名实体识别（NER）任务为例来说明这一点，如前所述，该任务旨在识别给定词语的类别。
因此，例如在此处，我们希望将“teddy bear”（泰迪熊）识别为一个实体。
我想为此应采用分类评估指标，但并非在句子层面，而是更侧重于……
无论是在词元（token）层面，还是在实体类型（entity type）层面。具体而言，我的意思是：假设你有一个类别，比如“地点”（location），而你想了解模型在该类别中对词语的预测效果如何。
那么，你通常会将这些评估指标按该类别进行聚合。
好的。
好的，我们来看最后一个类别，也就是我之前提到的最受欢迎的类别。
文本输入，文本输出。我以机器翻译任务为例来说明这一点，该任务涉及
将文本从源语言翻译成目标语言。此处展示了一个示例，其中包含
英语到法语。如此可爱的泰迪熊正在阅读，一只可爱的毛绒玩具正在读书。
因此，获取数据集难度更大，因为此处需要成对的文本。
有一个非常流行的数据集名为WMT，即“机器翻译研讨会”。而该数据集
包含大量不同语言的成对语句序列。例如，其中包含英语、法语、英语、德语等语句，这些数据源自欧洲议会数据集。
例如，这些语句来自欧洲议会数据集，包括英语、法语、英语和德语。
好的，因此要评估这些模型——即评估您模型的性能——实际上要复杂得多。
这很棘手，因为正如你所能想象的，翻译某段内容可能有多种不同的方式。我确信
在座的许多人都是双语者，且具备试译和校对经验。因此，没错，正是这一点让这项工作
变得困难。过去，人们曾采用若干基于规则的指标来完成这项任务。其中一种你可能
听说过的是BLEU。BLEU代表“双语评估替补”（Bilingual Evaluation Understudy）。
它用于衡量你的译文与参考文本之间的匹配程度。
ROUGE的情况类似，它实际上是一组指标，但以不同方式体现这一评估目标。
机器学习社区很有趣，因为“blue”（蓝色）——我不确定你是否知道，“法语”中“bleu”意为“蓝色”，但
“rouge”意为“红色”。因此，他们确实在其中加入了一些趣味性。但这些评估指标的问题在于，
你始终需要一个参考文本，也就是说，你基本上需要标注数据。而在实际应用中，
获取标注数据成本非常高昂，需要耗费大量时间与资金。
我们将在本课程后续内容中看到，随着我们在大语言模型（LLM）领域取得的进展，
或者整个社区在大语言模型（LLM）领域取得的进展，我们实际上可以摒弃这些基于参考标准的方法。
评估指标，并转向更少依赖参考文本的指标类型。我们稍后会看到这一点。
然后，我要介绍的最后一个有时被人们使用的指标称为
困惑度（Perplexity）。而困惑度仅考察模型输出的概率值。
它本质上是对模型对其自身输出感到意外程度的量化。
因此，蓝色与ROUGE指标越高越好，而复杂度则越低越好。
我想，大语言模型（LLMs）自2022年起便成为热门话题，但实际上该领域的历史要久远得多。
远早于那一年。因此，在20世纪80年代，我们稍后便会看到这一点。但当时已存在一类模型，
实际上早在80年代就已占到约三分之一。而到了90年代，我们已有大语言模型（LLMs），稍后也会看到。
但当时的问题在于，我们尚未拥有互联网，也没有大量
计算能力。我想这曾是限制此类模型发展的关键因素之一，导致如今这类模型无法被训练出来。
然后，近期我们取得了若干重要进展。
Word2Vec 实际上是早期开创性工作之一，旨在计算具有实际意义的词嵌入。
我们稍后会看到这一点。接着，当然还有Transformer模型，它出自一篇发表于2017年的论文，而该论文基本上构成了当今所见模型的基础。
然后这些模型仅通过算力，以及数据规模两方面不断扩展。
接着这些模型仅通过算力，以及数据规模两方面不断扩展。
用于训练它们的数据。正因如此，大语言模型（LLMs）才得名。我想这些模型更偏向于2020年代的技术。
但没错，我想我们很快就会见到它们。很好。那么，关于整体概况，大家有什么问题吗？
很好。大家都没问题吧？很好。那么，我想首先向自己提出的问题是
我们的目标是构建一个能够处理文本的模型。但模型本身理解的是数字，而非文本。
它们实际上并不理解文本。因此，我们需要对文本进行某种处理，使其变得更可量化，
从而让模型能够理解。例如，我们来看一个句子，
一只可爱的泰迪熊正在阅读，你首先需要问自己：如何将这句话切分后输入模型？
因此，这一部分被称为“分词”（tokenization）。其含义是
基本上按照某种任意的文本单位对文本进行切分。
因此，实现这一点有多种方法。我想第一种方法是完全随意地进行。
例如，此处的“A”将是一个文本单元，
“可爱的”将是另一个文本单元，“泰迪熊”又是一个文本单元，依此类推。
顺便提一下，文本的基本单位称为“词元”（token），因此该方法被称为“词元化”（tokenization）。
另一种方法是直接按单词进行切分。
但我想任何方法都各有优劣。我想我们希望实现的目标之一是
目的是让我们能够以一种有意义的方式表示这些标记。
因此，在词级别上执行此操作的一个缺点是，最终会得到外观相似的词，
但它们实际上被视为不同的标记。我想此处的局限性在于
需要为这些相似但又不同的词元计算嵌入向量，并以某种方式使其嵌入向量彼此接近。
因此，我将为你举一个例子。假设我有单词“bear”（熊），
然后你还有另一个单词，即其复数形式“bears”（熊们）。这两个单词非常相似。仅
一个是单数，另一个是复数。如果我们继续采用词级别分词，
那么最终只会得到两个不同的实体，而它们本质上仅被视为
彼此不同。同样地，“run”和“runs”也是如此，即动词的不同形式。因此，
人们深入研究了一类称为子词分词器（subword tokenizers）的分词器，
其核心思路是利用单词的词根，以识别这些单词中共同存在的词根。
例如，在“bear”和“bears”中，你都会得到“bear”这一词干部分。
将在一定程度上共享。因此，我认为其优势在于你能利用单词的词根，
但此处的缺点是，你的序列长度会变长。我们随后将看到为何这是个缺点。
我想稍后可以为你提前透露一下：这些模型的复杂度
也取决于序列长度。因此，需要处理的词元（tokens）越多，
模型运行所需的时间就越长，因为它本质上需要处理所有这些
词元。这就是一个缺点。优点在于它利用了单词的词根；缺点则在于它只会使你的
序列更长。好的，您还有最后一类分词方法，
即直接按字符级别进行分词，也就是将所有字符逐一拆分。因此，在此处，
我想，您和我平时发送消息时，有时会出现拼写错误。
而采用子词（subword）方式进行分词时，你可能无法识别出拼写错误的单词。
而字符级（character-level）分词器则可以——我想——对此加以考虑。
但此处的问题在于，序列长度会变得长得多、多得多。
更长，这会使你的模型处理该序列所需的时间大大增加。
因此，这是第一个缺点。另一个缺点则是，当你试图表示这些标记中的每一个时，
我想，很难确切理解单个字母的表征究竟意味着什么。
比如，你所说的字母的表征到底指什么？非常难。
很好。我来快速小结一下。词级别是一种极其朴素、极其简单的方法，
我想，就是将文本随意切分为若干单元。但问题在于，正如我们之前提到的，
我们并不利用词根。
每当你对某物进行切分，然后在推理阶段需要做出预测时，
我想你有一个前提条件，即你需要拥有该词元。
你在训练期间所见到的词。你的训练集必须包含这些词。
问题在于，假设在推理阶段，你将文本切分为单词。而
假设某个单词在训练期间未曾出现过，你就需要将其标记为“未知”。
因此，这一现象被称为“OOV”（词汇表外词）。
幸运的是，子词级分词器能在一定程度上缓解该问题。因此，你面临
OOV 的风险较低，但仍有可能发生。而正如我们之前在优势方面所提到的，
你利用词语的词根。而字符级处理则对我们的拼写错误具有鲁棒性。
同时也对大小写错误具有鲁棒性。但问题在于，这会使计算速度显著变慢。而且你的
序列会变得非常、非常长，这也会大幅增加推理时间。
这听起来不错。我想这确实是处理文本相关事务的基础方法。
但没错，整体来看这并不合理。很好。好的。那么现在，好的，我们所做的就是
输入一段文本。我们所做的是将其切分为若干部分，这些部分本质上就是词元（tokens）。
因此，为了让我们的模型理解这些词元（tokens），我们需要为它们各自找到一种表示形式。
因此，接下来我们将重点考察这一问题。这种表示方式被称为词表示（word representation），或更准确地说，
应称为词元表示（token representation）。我们的目标是找到一种方法来
表示这些词元中的每一个。因此，实现这一目标最简单、最直接的方法就是为每个单词或每个词元分配一个独热向量。
例如，假设我们的词表包含三个词元：book（书）、soft（柔软）和 teddy bears（泰迪熊）。
我们将拥有，比如说，“soft”对应一个[1, 0, 0]向量。
泰迪熊，比如说，是一个010向量；而书，比如说，是一个001向量。
这种表示法被称为“独热编码”（OHE），是我们通常所见的形式。太酷了！没错，这是一种
表示我们词元的方法。但人们真正想做的，其实是将这些词元相互进行比较。
基本上就是观察哪些向量彼此之间更为相似。因此，人们常用的一种相似度度量方法叫做余弦相似度。
我不确定你是否听说过这个概念。我们可以将其理解为：观察这些向量在n维空间中所形成的夹角。
并
如果，我想它们指向相同的方向，那么它们可能相似；
如果它们相互正交，那么它们可能在某种程度上彼此独立；如果它们完全相反，
那么它们可能互为对立。这基本上就是我们希望采用的思维模型。因此，问题在于
如果你以独热（one-hot）方式表示词元，那么最终所有向量将彼此正交。
这就是问题所在。因此，理想情况下，我们希望语义相同或相近的词元之间具有较高的相似度。
而语义不相关的词元之间则应具有较低的相似度。
类似地，就像……关于不同事物，使其彼此更趋于正交。因此，此处我仅出于图示目的，
以泰迪熊为例：泰迪熊是柔软的。因此，你希望“泰迪熊”与“柔软”之间具备，
我想，较高的相似度；而假设“泰迪熊”与“书”之间则基本相互独立，
你希望它们更接近零。因此，这就是你的目标。使用独热编码（one-hot encoding）时，你就能达到这一目标。
这就是你的目标。是的。抱歉。哦，我明白了。问题是：你为什么在意范数（norm）？
所以，我想余弦相似度（cosine similarity）实际上就是通过范数进行归一化的。正是如此。
乘积。哦，你的意思是，我为什么刚才把那个乘积放在这里，而不是放两个？
哦，我明白了。你的问题是：我们为何不关心范数？
很好。我想观众已经明白这个问题了。我想这些度量方式，它们全都是……你知道的，
度量方法。人们提出了各种方法来尝试捕捉这类相似性。
所以我想，你为何不关注范数呢？我想这正是人们尝试量化该问题的方式。
我想你需要考察你的向量是如何训练的，以及范数是否具有意义。
将表明某种情况。我想我能给出的最佳答案是，这大概是一种衡量方式。
这并非一种完美的衡量方式。是的。人们也可能将该产品用作一种衡量标准。但确实如此，
我并没有一个特别出色的答案提供给您。好的。但只要您能捕捉到——我想——这些
向量，它们具有方向性；通常而言，你关注的往往是它们之间的夹角。
没错，通常你并不会真正考虑其模长（范数）。
很好。大家有问题吗？还有其他问题吗？是的。
是的。
是的。
是的。
这是个非常好的问题。问题主要围绕词汇量的大小，以及该大小如何影响对词（word）、子词（subword）等单元的选择，并且这种影响在不同语言间有何差异。
这是个非常好的问题。问题聚焦于词汇规模，以及该规模如何指导我们在词、子词层面做出选择；同时，这种指导方式会因语言而异。
因此，我想说，这首先确实取决于您试图完成的具体任务。如果您的
任务仅涉及一种语言，因此你只需使用该语言本身。
通常你会选择子词（subword）分词器，原因正是我们此处所提到的。
因此，子词分词是一种不错的折中方案，既能通过词根识别单词，又能充分利用这一特性。
同时也更少遭遇未登录词（OOV）风险。因此，就词表规模而言，我知道研究人员曾
尝试过各种不同方案。我认为，对于英语而言，词表规模通常设定在数万量级。
但如今，各类模型的词表设计已有所不同。
它们是多语言的，同时也涉及编码。因此，您会发现当前词汇量
有时高达数十万级别。好的，就中文而言，我想您
面临的是所用字符的差异。而对于拉丁语系，我想就是字母表
我们早已习以为常，但当然，对于其他语言，情况也类似，只是需采用
我想，目标语言的字符。因此，是的，我估计数量级为数万
一种语言，若为多语种，则达数十万。是的，这些就是大致的数量级。
你希望达到的数值量级。很好，是的。非常棒的问题。那么问题来了：你如何获取
这些嵌入向量？实际上，这正是下一张幻灯片的内容。我们接下来将讨论这一点。
很好。那么，好的，现在我们已知独热编码（one-hot encoding）并非表示词元（tokens）的理想方式，
我们希望做的是从数据中学习这些嵌入表示。因此，我之前提到过，
你知道，在2010年代曾发表过一篇论文，我认为是2013年发表的，名为《Word2Vec》。
它之所以如此流行，是因为该研究展示了一种非常直观且可解释的方法。
理解这些词嵌入的一种方式，因为人们曾这样表述：例如，“国王”之于“女王”，
就如同“巴黎”之于“法国”，“柏林”之于“德国”。因此，本质上存在一种方法，
能够对这些词嵌入做出合理解释。那么现在的问题是：他们是如何做到这一点的？
因此，他们有两种计算这些嵌入向量的方法。其中一种方法称为连续词袋（continuous bag of words），
另一种称为跳元模型（skipgram），但二者均基于同一核心思想：即充分利用我们已有的文本，
然后尝试根据文本中的部分内容来预测文本中另一部分的内容。
以“上下文”为例。例如，在连续词袋（CBOW）模型中，目标是综合考虑
某个目标词周围的词语，并以此预测该目标词。
而Skip-gram模型则恰恰相反：你从一个目标词出发，旨在预测其周围词语。
其周围的词语。因此，我猜这项任务通常被称为代理任务（proxy task），
因为归根结底，在这项练习中，我们真正关心的并非一定是预测
下一个词，至少目前还不是。我们的目标是学习这些词语的表征。
富有意义。因此，此处的核心思想是：如果你的模型以某种方式掌握了预测下一个词的能力，
那么就意味着该模型在一定程度上理解了语言的运作机制，
而这恰恰正是你所追求的目标。你本质上需要的是一种能准确反映……的嵌入表示，
我想，所谓“语言”，即“国王与王后”或类似关系，如“巴黎与法国”，
也就是说，巴黎是法国的首都。你希望将这类关联嵌入表征之中。
接下来，我们通过一个非常简单的例子来说明这种表征的具体形式。
因此，在我们的示例中，假设我们的代理任务是预测下一个词。
此处，我们采用一种非常基础的神经网络模型，该模型本质上接收一个大小为 V 的向量，
经过若干矩阵乘法运算并加上一个偏置项，从而得到隐藏状态；然后再经过另一组运算。
通过多次乘法运算得到最终向量。因此，此处本质上是一个非常简单的神经网络。
输入维度为 V，隐藏层维度为 D，而 D 通常远小于词汇表大小。
词汇表大小通常为数万或数十万。因此，D 是
通常为数百维，例如768维就是一种维度示例。因此，其维度要小得多。
因此，我们试图通过这一代理任务来学习词的表示。
具体做法是将词语作为输入，并预测下一个词。
那么我们从序列的第一个词开始。顺便提一下，我将“token”和“词”视为同义词，可互换使用。
假设我们有一个词 A，且希望预测下一个词，即词 Q。
我们的做法是：取词 A，并采用其独热编码（one-hot encoding）表示。
然后将其输入网络。因此，如果你熟悉神经网络，
那么此处进行的，我猜，是某个矩阵与该向量之间的乘法运算。
因此你得到一个隐藏状态表示，它是一个维度为 D 的向量。此处，我们假设其为
0.2 和 0.9。因此 D 等于 2。接着，我想这里还有另一次前向传播。然后你得到，
经过 softmax 层后的一组概率值，用于估算下一个词是什么。
因此，在本例中，词汇表大小为六。第一个词以某一概率被预测
0.2，第二个词为0.4，而本例中其余所有词均为0.1。
因此，假设我们希望以某种方式最大化预测结果，使其对应词汇表中的第二个词，
即概率值0.4。因此，我们基本上将预测结果与……我猜是……进行比较，
0100，即词汇表中第二个词的表示形式。
然后我们进行反向传播，并更新权重。我不确定是否所有人都熟悉这一部分，
但此处的核心思想是：一旦获得预测结果，就计算损失值，通常情况下
交叉熵，用于衡量你的预测结果与真实答案之间的偏差程度。而基于该偏差，
你将更新权重，从而使预测结果更接近真实值。
这就是你要执行的操作。随后，你重复这一过程；假设你选取单词“cute”，
正如我们之前所说，这是词汇表中的第二个词。因此，其独热（one-hot）
编码表示为 0100。接着，你将该向量输入网络，得到一个隐藏状态，
比如该向量为 0.8 和 0.4，然后再次执行该操作。而你的目标是进行预测
下一个词元。接着是“泰迪熊”。因此，您现在可以看到，在此示例中，您的模型
预测的下一个词大致呈均匀分布，但您希望以某种方式
提高“泰迪熊”的预测概率。因此，您需反复对所有词语执行此操作。
而最终，你将获得一个能够学习预测下一个词的模型，
这本质上就是代理任务。接下来，你将提取该模型所学到的表征，
即图中绿色的单元。因此，现在每当出现一个词时，
你只需将其表示为独热编码（one-hot encoding）形式，然后将其与这些权重相乘，
从而得到绿色的表示向量，而这便是你的词向量表示。
这样讲清楚了吗？是的。
是的，非常好的问题。是的，非常好的问题。这个问题是关于V代表什么，
以及为什么只有六个？是的，在这个例子中，我们仅有六个可能的词，
这实际上就是词汇表的大小，仅是一个非常简单的双词示例，因为
练习，还有很多种。因此，我猜这便是语言所面临的一项挑战。所以你能够
从技术上讲拥有大量词语变体，这正是为何若采用词级别的方式将文本切分为词元，
最终可能导致词汇表变得非常庞大，因为你需要涵盖所有这些变体。
针对给定单词的所有变体。另外，我想指出的另一点是
假设你的词汇表大小为六，即训练时所见的六个单词。
但在推理阶段，若出现一个训练时未曾见过的单词，会发生什么情况
时间。因此，通常人们的应对方法是预留一个位置，用于表示所谓的“未知词元”或“词汇表外词元”，这本质上可视为一个容纳所有未能识别内容的“桶”。
所谓“未知词元”或“词汇表外词元”，本质上可视为一个容纳所有未能识别内容的“桶”。
因此，假设在推理阶段，你遇到……
一个你无法识别的词元，它们都会采用该表示形式，即
未知词元表示。顺便提一句，我认为基于词级别的分词器
在这方面存在一定困难，因为其面临未登录词（OOV）问题的概率要大得多
词元。子词级别出现该问题的概率较低。而字符级别，我猜你不会遇到这个问题。
这能解答你的疑问吗？是的。非常好的问题。那么第一个问题是：
你如何判断训练何时结束？关于代理任务，关键在于：当你训练模型时，
我猜你真正的目标其实并非真正学习——我的意思是，在本例中，并非真正学习如何预测下一个词。
你的目标是获得有意义的表征。但你可以采取的方法是，以某种方式追踪你所追求的代理测试（proxy test）的损失函数，
同时也兼顾其他因素。
这并不一定是你的最终目标。因此，我认为一种非常合理的方法是
等待模型收敛后再进行下一步。具体而言，你需持续跟踪损失值，
以“轮次（epoch）”为横坐标——即模型遍历整个训练集的次数。
因此，您需对比这些不同的曲线。当该曲线趋于收敛时，通常便是停止训练过程的合适时机，随后即可检验结果是否合理。
当然，这取决于您的下游任务。但这是其中一种方法。好的，那么您的第二个问题——抱歉，请您重复一下第二个问题。
[翻译缺失]
问题？是的。是的。哦，非常好的问题。问题是：你如何判断生成过程何时结束？
停止？我想，否则它就会一直运行下去，永不停止。所以，没错，正是如此。因此，你需设置
若干空间标记（spatial tokens）。通常你会设置“序列结束”标记（end of sequence），即“序列结束”。通常情况下，当
生成了序列结束标记（end-of-sequence token）后，模型便停止生成。好的。那么第二个问题是：
是什么决定了隐藏层的大小？我认为这需要权衡取舍。因为您希望
嵌入（embedding）足够丰富，从而能为下游任务提供充分的信息。因此对于
举例来说，如果你希望以某种方式获取某个句子的嵌入表示，
再比如，你要执行一项非常非常专业化的任务——这类任务往往具有大量不同的输出结果，
那么你可能需要一个能充分表征这些信息的向量。因此，你或许需要一个维度更高的向量。但如果你
执行的任务非常简单，或许向量维度更小，这样才合理。因此，我推测你的
隐藏层维度大小也会影响后续所运行任务的复杂度。因为显然，
向量越长，所需计算量就越大，因此你的推理速度可能会变慢。
更昂贵，等等。因此，我想影响因素有很多。
首先，是下游任务的复杂程度；其次，您对延迟、成本等指标的敏感度如何；
因此，这实际上是一种权衡取舍。但在实际应用中，您通常会看到嵌入向量的
拥有数百甚至数千个（参数）。当然，众所周知，这些模型一直在不断增大。因此
具体数字可能会变化，但你所关注的数量级大致就是如此。
没错，这确实是经验性的结论。是的，我想你也可以参考他人已有的研究发现。
然后就从那里开始。是的，但768，还有，诸如此类的数字，通常是人们会采用的。
是的。很好。是的。
是的。
是的。问题在于：如何区分拼写相同但语境不同的词语？
所以你比我领先多了。这基本上就是基础内容。接下来，我们将探讨
能够解决这类问题的方法，即如何在句子中对词语进行上下文化处理。
所以，是的。稍后我们就会看到这一点。很好。不过时间已超。所以我得赶紧继续了。
好的。那么，我们现在做的是了解如何学习词元（token）的表征。
但我想，你可能还想获得句子或文本片段的表征。
因此，用我们之前看到的方法来实现这一点，一种非常简单直接的方式是取词的平均值，
比如说，词向量表示的平均值。但问题在于，你会丢失大量语义信息，
你会丢失词序，会丢失……我想在这里，你指出得非常到位，
你所学习到的表征是针对每个词元（token）特有的，与其所在位置无关。
因此，我们有一类模型旨在捕捉文本呈现时的序列性特征。
接下来我们将介绍RNN，即循环神经网络（Recurrent Neural Network）。
因此，循环神经网络（RNN）所做的，并非逐词处理，而是持续维护一个到目前为止的句子隐式表示，并逐个处理词元。
正如我之前提到的，这一技术实际上早在相当长一段时间前就已被提出。
所以，正如我之前提到的，这项技术实际上早在相当长一段时间前就已被提出。
以前，即20世纪80年代。该模型的特点在于，它会考虑词语或词元出现的顺序。
因此，在本例中，您从句子最开头开始——我猜是——进行处理，
此时存在一些被称为“A”的虚拟隐藏状态。
记为 A 或 H，它被称为隐状态激活值，有时也称为上下文向量。
并且你有一个模块，用于综合考虑截至目前的隐状态，
以及时间步 T 处的单词。此处为时间步一。因此，该模块的作用是接收
当前句子的含义，并同时考虑正在发生的词语。
并生成一个输出向量，此处可用于尝试预测下一个词。因此，
例如，此处我们拥有这一隐状态以及对词语的这种表征，随后你
此蓝色框内包含若干矩阵乘法运算，同时生成一个输出向量，用于训练模型以预测下一个词。
然后，你通过持续维护这一隐藏状态、持续追踪该隐藏状态，不断重复这一过程。
因此，你反复执行该流程。
我想，你对这一隐藏状态的理解方式是：它代表了截至目前为止的序列处理过程。
因此，RNN 的一个优点在于，此时词序变得重要了。
同时，你也能以更自然的方式对句子进行编码。
那么，我们来大致看看它的工作原理。
我们沿用之前那个经典示例：一只可爱的泰迪熊正在阅读。
因此，你首先获得词元 A，接着找到包含该词元的向量，将其输入网络，计算隐藏状态，并尝试预测“cute”（可爱的）。但随后，你会持续追踪该过程。
隐藏状态。然后将这些隐藏状态输入到另一个模块中。同时，你还需考虑后续的词语。
因此，你不仅考虑当前词语本身，还考虑到目前为止句子的隐藏状态，
并反复尝试预测下一个词语，一次又一次地进行预测。
因此，这就是循环神经网络（RNN）。
RNN 曾被用于大量任务，其方式与我们之前看到的类别映射类似。
在分类任务中，你基本上可以使用句子中最后一个词所对应的隐藏状态。例如，若你想进行预测
评论分析，例如评论的情感倾向，你基本上会取此处最后一个向量，并尝试
将其投影到预测结果或你希望预测的标签所对应的空间中。因此，
举例来说，若需判断正面或负面情感，我们基本上会将该向量投影至该空间。
你可以在此处执行该操作。对于多分类任务，你基本上会采用目标词元的表征，
然后对该表征进行投影。而对于生成任务，你则基本会
先处理整个源文本，再得到一个上下文向量（即激活向量）。
处理结束时的隐藏状态，随后将用于解码输出
预测。你正是以这种方式将RNN应用于上述每一项任务。因此，
如今你实际上很少听说RNN，是因为它们虽具有一些优势，但缺点更多。
因此，其中一个缺点是，句子的含义基本上完全封装于该隐藏状态中。
因此，你会遇到长程依赖问题，这本质上会削弱模型“记忆”其过去所见内容的能力。

这正是为何出现了另一类试图在RNN基础上构建的模型。这类模型被称为
LSTM（长短期记忆网络）。该扩展的目标是提供一种方法，以某种方式
跟踪那些被引述为“重要需记住”的信息，同时保留隐藏状态。
我们之前讨论过的状态。因此，此处的 A(t) 即为你的激活值，
本质上是到目前为止已编码的序列。接着，你还需要追踪另一个量，
称为细胞状态（cell states），此处记作 c。
因此，这种架构旨在改进该部分，但我想它也并非尽善尽美。
但没错，这正是基于RNN方法的主要问题，即它们存在
一种倾向于遗忘过去信息的问题。因此，您会在文献中看到这一现象
这一现象被称为梯度消失。
它之所以被称为“梯度消失”，原因如下——我知道时间所剩无几，但我还是简要解释一下这部分。
为了预测最后一个词，你实际上依赖于此前出现的每一个隐藏状态。
目前一切顺利。因此，每当您希望更新模型的权重以使此处的预测
与实际预测结果相匹配时，在执行反向传播过程中，
您必须以某种方式将损失（此处的数值）纳入考量——该值本质上不仅取决于单一因素
这一计算过程，而且还是以顺序方式进行的此类计算或该类计算。
因此，你就会遇到这样一种现象：试图（我猜）沿时间方向进行反向传播。
但问题在于实际操作中，当你将其写下来时，结果会非常难看。
公式，但当你将其写下来时，最终会变成一系列量的乘积
这些量可以——因此，若其值大于一，则结果将爆炸性增长；若小于一，则结果将趋于消失，
因为如果你将许多小于一的数相乘，结果就会趋近于零。所以我想
如果你正在尝试更新某个趋近于零的量，那么你基本上会遇到
与执行更新本身类似的困难。因此，这是一种高层次的直观理解。这并非本课程的重点，
这也是我未深入讲解这些复杂公式的原因，但我希望你能
得出这样一个观点：由于这种特性，它在记忆过去事物方面表现不佳。
我想这是一种“顺序性”特征。这说得通吗？好的，希望接下来的内容能让您更明白。
但在此之前，我先简要回顾一下我们已看到的内容。我们的目标是表示文本。
因此，我们首先从表示词语或词元开始，这正是我们尝试用词向量（word2vec）实现的目标。
我们发现，利用代理任务来学习这种表示是一种有效的方法，
但这种方法存在诸多局限性。其中一项你已提到的局限是，它并非
了解上下文，且“ordered”一词不计入考量。因此，你还有另一类方法
能够兼顾词语信息，但在序列变得极长时，它们在跟踪信息方面会遇到困难。
于是便出现了梯度消失问题。
或长程依赖关系。因此，每当您看到这一术语时，基本指的就是这一点。
此外，还有另一点我尚未提及，即计算速度非常慢。
因此，在训练这些模型时（即训练阶段），为了预测该词，
你基本上需要预先计算所有种子和状态。因此，当你的序列变得非常长时，
计算所需时间就会变得极长。
因此，出于所有这些原因，我猜，是出于哪些原因？所以，就这一事实而言……
该模型难以记住过去的信息，人们曾尝试在当前内容与过去内容之间建立更直接的联系。
这正是注意力机制背后的核心思想。
因此，注意力机制的作用是，在我们当前处理的内容与相关信息之间建立直接关联。
预测以及来自过去的信息。因此，在这个例子中，假设我正尝试将一句英文翻译成法文。
所以在这里，我猜输入句子是给定的，
我正在计算隐藏状态，逐词处理，这是我的传统方法。
循环神经网络（RNN）。因此，AQ泰迪熊正在阅读，此处我有一个隐状态，随后对其进行解码。
你可以设想，在生成译文的下一个词时，
若我能知道我正试图预测的是哪个词，那将非常有利。或者说，
如果我能快速浏览输入文本的某个特定区域，那就太好了。因此，
注意力机制的核心思想，是在你试图预测的内容与之前的内容之间建立直接关联。
这就是注意力机制背后的理念。它于2014年被提出。是的，
同样，这旨在解决长程依赖性问题。
因此，是的，我们希望在此示例中实现这一点。而这一概念实际上将成为本课程的关键内容。
因为我们将看到，注意力机制正是实现这一目标的核心所在。
以使所有（我是指大部分）事物正常运行。而这实际上正是其核心原则。
变压器（Transformer）论文正是基于这一原则。因此，我们将在此课程中学习的这一核心架构——
变压器（Transformer），于2017年首次提出。
本文题为《注意力机制就是你所需要的》。因此，仅从标题便可看出，
作者希望仅依赖该部分（即注意力机制）。因此，作者试图摆脱
这种按顺序处理文本的方式，转而让模型直接具备
与文本所有部分同时建立直接连接。这种机制被称为自注意力（self-attention）。
因此，他们将该方法应用于翻译任务，并很快意识到——你知道的——
它取得了极佳的效果。现在我们回到仍在使用的例子：一只急性子的泰迪熊正在阅读。
这里，我们要说的是：为了计算“teddy bear”这个词元的表征，
我们将同时关注序列中所有其他词元。
并通过直接连接实现。因此，回到你的问题：此处我们会拥有一个
泰迪熊的表征，该表征在它所处的具体语境中具有唯一性。
因此回到你关于“河岸”和“抢劫银行”的问题——在此例中，“bank”一词便具有不同的表征。
这就是该理念的核心。我想，这一理念的大致含义是否说得通？
同样，这被称为自注意力机制。
但我时间还够吗？好的，很好。这就是核心思想。接下来我将介绍
另一组概念——更多是术语性内容，但它们将极为重要。
因此，当您希望用某物来表达另一物时，我们会使用“键”（key）一词，抱歉，
查询（query）、键（key）和值（value），即 Q、K 和 V。因此，在本例中，我们的目标是确定
查询“泰迪熊”与其他哪些词元（tokens）更为相似。因此，此处的问题是，
好的，你有一个查询向量，你想了解哪些其他词元与它最相似。
因此，你需要考察所有其他词元，而这些词元本质上由键（keys）和值（values）构成。
所以我们将用查询向量与键向量进行比较，以量化它们之间的相似程度。
你的查询将针对给定的键，并获取对应的值。
我们将在本例中看到这一点。假设你想用其他所有词来表达“泰迪熊”。
你将执行的操作是：以“泰迪熊”作为查询，然后
将该查询与所有其他键进行比较，以确定哪些元素更为相似，然后等待
与更相似的那些键关联，并获取其对应的值。因此，这是关于这些机制运作方式的一个高度概括性概念。
这些机制的工作原理即如此。当然，我们后续将详细探究其具体运作方式，但以上便是其基本思想。
好的，很好。说到查询（query）、键（key）和值（value），我们还将看到，以这种方式表达的一个优势在于，
我们可以用矩阵形式在整个序列上执行这种自注意力（self-attention）计算。
而GPU非常擅长处理矩阵运算，因此这种表达方式实际上就是为硬件量身定制的。
我们所拥有的。我想我在此提到的内容可用查询（query）与键（key）的softmax形式来表达。
这本质上是一种为各个值分配权重的方法，用以表明哪些值将更为重要。
例如，若某个值更为重要，则其对应的权重就更大。
另一个重要性较低的指标，其权重较小，你基本上将其乘以对应数值。
所以别担心，之后我们会给出一个详细示例。如果目前听起来仍非常——你知道的——
抽象模糊，请放心，我们随后会进行详细讲解。没错，这就是其运作方式。
好的，很好。关于“自注意力”（self-attention）机制，大家有什么问题吗？是的。
这是个非常好的问题。问题是：什么是“值”（value）？什么是“键”（key）？我想大家可能还想知道：这些量是如何得到的？
它们又分别代表什么含义？首先，我想强调一点：这些量都是通过学习得到的。
因此你并未修正它们。但从解释的角度来看，你可以理解为：
键（key）的作用在于帮助你判断哪一个元素与查询最相似；而值（value）则是
与该元素实际关联的具体数值。因此，此处你会得到类似如下结构的内容：
你想用所有这些值来表达该结果。因此，你加权平均中的权重
基本上就是查询（query）与键（key）之间的点积。
而值（value）则是我们实际使用的向量。但同样，这些参数都是通过学习得到的。
有件事我之前没提过，但你准确地指出了它。因此，我们实际上将进行
投影运算来获取这些量。而这些投影实际上由模型学习得到。
很好。好的，太棒了。那么，接下来我们有15分钟时间来讨论该架构。
好的，那么
在极高层面，为实现自注意力机制，
作者提出了一种由两部分组成的架构：一个编码器，位于
左侧为编码器，右侧为解码器。因此，他们所应用的任务是翻译。
我们将输入文本（即源语言文本）送入编码器进行处理。
而送入解码器的则是您所预测的目标语言文本。
因此，高层次的思路是：通过编码器处理输入文本，从而计算出具有实际意义的嵌入表示。
并且你希望应用这种自注意力机制，
即希望将每个词元的表征计算为其他词元的函数。
你通过使用一种称为“注意力层”的结构来实现这一点。因此是多头注意力层，
但“多头”仅指以不同方式执行该计算，以便模型能够学习不同的表征或不同的投影。
但此处的核心思想是
你将输入你的文本，而该文本中的所有词元（tokens）
将彼此进行注意力计算。例如，“一只可爱的泰迪熊正在阅读”，
你将计算该文本中所有词元的表征，本质上是作为
其他人的功能。而你将通过编码器来实现这一点。因此，此处采用多头
注意力机制，随后是一个前馈层，其作用是让模型学习
另一种类型的投影。在编码过程结束时，你将获得
输入句子中各词元的丰富表征。
目前一切顺利。但接下来，你的目标是实际翻译输入句子。因此，你将
以起始句标记开始你的翻译，我们假设如此，
这是你的第一个词元。接下来，你将利用输入句子中的所有表示来确定下一个要预测的内容。
因此，我刚才所说的，就是交叉注意力层，也就是第二个存储模块。
这一层，本质上……
你知道，你看，我不确定你是否看到了箭头，但有两个箭头来自编码器，
一个箭头来自解码器。有谁可以告诉我，解码器输出的这个误差
代表什么？是查询（query）、键（key）还是值（value）？
是的，概率约为三分之一，即百分之三十三。谁想尝试一下？是关键词吗？好的。
嗯，查询。好的。思考这个问题的方法是，你要问自己：
输入中哪些词语是关键的？对吧。因此，你本质上想了解的是，在给定条件下
你的查询是：输入中哪些元素是关键的？因此，此处这个箭头确实代表
查询，因为这是你希望推断出的内容。而键（keys）和值（values）实际上
来自编码器，本质上源自输入序列。接着你有
另一个注意力层，即此处所示的这一层。该层旨在确定在解码输出句子时，哪些其他词元对预测下一个词元有用。
因此，假设你开始解码，并说道：
假设你，你知道，开始解码并说：
“en nous sans pollution”是法语，用于预测下一个词时，你本质上需要
判断到目前为止已翻译的词元将如何有助于预测下一个
词。这正是该注意力层的作用所在。它被称为“掩码式”，因为它仅关注
关注目前已翻译的词元。它不会查看尚未翻译的词元，因为
显然，这些词元尚未被翻译。因此，无法像在待预测词元的右侧那样进行处理。
很好。因此，在非常高的抽象层次上，你拥有这一注意力层，
它存在于编码器中，也存在于解码器中，但具有多种——我猜是——
应用场景。因此，此处的注意力层旨在根据输入句子自身来计算其嵌入表示。
然后是解码器中的那些嵌入，即第一个、带掩码的
自注意力层旨在将某事物表达为所有已解码内容的函数。
到目前为止。而第二个——交叉注意力层，则试图将事物表达为输入中所见内容的函数。
因此，此处由于你拥有指向不同部分的直接连接，
词元（tokens），你并没有这种顺序感，对吧？因为在循环神经网络（RNN）中，你本质上是
逐个表达信息的。因此，你对词语顺序有一定感知；但在这里，你却失去了这种感知，
因为这是一种直接连接，这正是需要位置编码的原因。
这些用于标示该词在序列中的位置。
我们今天不会深入探讨这部分内容，但我想特别指出这一点。
在非常宏观的层面上——我们将在详细示例中看到这一点——我们所做的，是为将一个句子从
从源语言到目标语言的转换过程中，我们首先会对文本进行分词处理，也就是说，
将其切分为若干任意单位，然后为这些词元学习对应的嵌入表示。
这便是输入嵌入（input embedding）的含义。接着，我们将加入一些编码信息，以表征……
到该位置。我们今天不讨论它，而是直接进入笔记部分。然后我们进入
编码器。编码器试图弄清楚如何将事物表示为其他事物的函数，
这些其他事物来自输入。因此，它在多头注意力层中完成这一任务。接着进入前馈网络。
整个神经网络，本质上只是一种将向量进行投影的方法，以便获得更多的自由度来学习各种内容。
然后，一旦你从输入中获得了这些表示，
你便开始执行翻译。因此，你首先输入起始标记（BOS token）。而你所要
尝试完成的任务是预测下一个词。因此，你会看到：目前已被翻译的词中，哪些对当前翻译是有用的？
这正是掩码多头注意力层所执行的操作。接着，你还有另一层注意力机制，其作用在于……
关于……
将内容表达为输入内容的函数，即此处的交叉注意力层。
然后，你有一个前馈神经网络，以再次提供更多的自由度。
最终，你得到一个向量，再将其送入 Softmax 函数。
这只是一种让你预测下一个词的方法。因此，你拥有一个大小为词汇表尺寸的向量。
词汇表尺寸。你将利用这些值来确定你的下一个词。
很简单，对吧？关于这一点，大家有什么问题吗？
是的。
好的，这是个很好的问题。问题是：“head”是什么意思？
所以我想我讲得太快了，某种程度上忽略了这一部分。但当你执行注意力机制时，
自注意力计算的基本过程是：让查询（query）与键（key）进行交互，然后获取对应的值（value）。
但没有任何限制阻止你重复执行这一操作多次。
因此，“头”（head）这一术语指代的是用于生成查询、键和值的投影矩阵。
当你拥有多个注意力头时，实际上是在让模型学习不同的投影。
因此，这本质上为模型提供了额外的自由度，
使其能够学习向量之间不同的关联关系。这是一个非常好的问题。
因此，通常会记为小写字母 h，表示头数（head count）。这正是它所对应的含义。
这是否解答了你的疑问？很好。非常棒。
好的。我们有很多内容需要讨论。但在这里，我实际上为此准备了一张幻灯片。因此，这是
你提到的多头机制。因此，我们本质上是并行地多次执行自注意力计算，
同样使用模型所学习的不同投影矩阵，
因此，如果你具备计算机视觉背景，其原理与此类似。
在卷积中使用多个滤波器。因此，这一思路非常相似。但我想此处有所不同。
因此问题是：这些投影是否不同？我们通常并不对参数施加约束。
我们只是让模型自主学习。但在实际中，模型往往倾向于学习表达同一含义的不同方式。
同样的情况。所以是的，通常情况下，并没有任何限制。
当然，也有一些论文深入探讨了“如果更改这一部分会怎样”，但通常而言，你并不受任何限制。
很好，太棒了。我再提一个技巧，另一个关于Transformer的技巧。
作者所采用的方法。因此它被称为标签平滑（label smoothing）。有谁听说过标签平滑？
好的。此处一个新概念是：在自然语言处理（NLP）中，当你想预测下一个词时，
表达方式不止一种。例如，你可以说“多么美好的一天”，也可以说“多么精彩的讲座”。
多么棒的一本书，多么棒的……总存在多种选择。例如，填补那个空缺的方式不止一种。
因此，标签平滑（label smoothing）是一种旨在直观应对该问题的技术。
它的做法是：不强制模型以100%的概率预测某个词，也不排除其他词语的可能性。
其作用是：好的，预测这个词，但该词实际可能并非目标词。
实际上，它的做法是采用独热编码（one-hot encoding），但并非将其设为
100%（即完全确定需预测的词），而是设为1减去ε，其余部分均分给ε
减一，我猜，是因为你在尝试进行预测。因此在实践中，这是一种
往往会使模型变得更为不确定的方法。例如，模型会对该预测结果信心不足，因为
你始终告诉它：“好，试着预测这个值”，但实际上该值可能并不正确。
但在实际应用中，作者发现该方法往往能提升BLEU等指标，而BLEU是翻译任务的一种代理评估指标。
因此，是的，我认为这种方法在自然语言处理（NLP）领域具有相当广泛的适用性。
所以，是的，这是值得掌握的一种方法。此外，我想目前还剩下大约20分钟。
谢尔温将为您完整演示一个端到端的示例。接着，您……
是的。
这个……哦，您？所以我想，此处您可以将其理解为某种东西，我猜是一种数量。它
未定义。因此是某个量。没错，这个 delta 就类似于独热编码（one-hot），如果你愿意这么理解的话。
没错。类似这样。没错，它也可以是一个常数。没错，没错。
所以问题是：这与探索漏洞（exploring exploits）是否存在关联？这是一个有趣的问题。
那么，顺便问一下，Softmask 为何要免费提供它？
没错。但我猜它当时仍然……所以，归根结底，您试图做的
是将您的预测结果与真实标签进行比较。因此，此处的问题在于，
你想与 1、0、0、0 进行比较吗？还是想与非 1 的某个值进行比较？
0、0？因此，我推测软掩码（softmask）并不支持这种操作。
没错。是的。所以我不确定之前是否已讲得非常清楚，但这个实际上就是标签。
我们试图预测的并非 1、0、0，而是以某种方式调整标签，从而使模型
我想，让模型预测结果时显得不那么确定，我想是这样。很好，谢谢！接着，是的，谢尔温。
好的，太好了。谢谢，我已了解。是的，因此我们基本上看到了 Transformer 的工作原理。
现在，我们将通过一个具体示例将所有内容整合起来。
好的，太棒了。那么我们再次采用我们最熟悉的示例：一只急性子的泰迪熊正在阅读，然后
我们将一起逐步完成每个步骤。首先，我们从分词（tokenization）开始。
因此，正如我们之前所说，我们可以采用任意的分解方式将该文本拆分为词元（tokens）。
然后，正如有人提到的，你需要某种方式来标示一个序列的起始和结束。
通常，这通过起始符（BOS）和结束符（EOS）这两个特殊词元来实现，因此你需要添加它们。
好的。现在我们来聚焦于每个词元表示的构成。
每个词元都有其通过学习获得的嵌入向量。此外，如我之前所提到的，为了了解
词语（更准确地说，是词元）在序列中的位置，你需要
一些以位置嵌入形式添加的信息。此处原始论文
采用了一种正弦与余弦函数的约定，将其以加性方式叠加到表征上。
因此这是一种逐元素相加。好的。很好。现在你已获得具备位置感知能力的
为你每个词元生成嵌入向量。然后对每个词元重复此操作。好的。现在你可以看到
所有这些嵌入向量以矩阵形式呈现，其尺寸为 D_model（即嵌入向量的维度大小）。
另一维则是序列的长度。
因此，通常为 N。到目前为止，这很合理。关于输入部分，大家有问题吗？好的，很好。
接下来，我们将把这一表示送入编码器。好的。如前所述，
你有“自注意力”这一概念。执行自注意力的方式是：首先取
该输入被投影到三个空间中。因此，将其投影到空间 WQ 中，便得到查询（queries）。
将相同的嵌入向量投影到空间 WK 中，便得到键（keys）。对值（values）也执行相同操作，
从而得到对应的值（values）。随后，WQ、WK 和 WV 由模型学习获得。它们本质上是线性投影矩阵。
矩阵。目前一切顺利。好的。那么，现在在牢记上述所有内容的前提下，你可以应用阿夫欣（Afshin）提到的公式，即自注意力公式：softmax(QKᵀ/√Dₖ) × V，该公式将由此生成另一个矩阵。
阿夫欣（Afshin）提到的公式，即自注意力公式：softmax(QKᵀ/√Dₖ) × V。
√Dₖ 乘以 V，由此得到一个全新的矩阵。
这就是第一步。现在我们稍作停顿，来观察这一计算在实际中是如何进行的，
以及每一步的具体含义。我们先来看 Q。当你计算 Q 时，
本质上是将你的嵌入向量投影到该空间中。你得到的是什么？你得到的是一个
一个矩阵，其中每一行代表一个给定的查询。
当你提到 K 的转置时，本质上是同类型的矩阵，但经过了转置，其中每一列代表每个词元的键表示。
现在让我们通过矩阵乘法将它们结合起来。因此，当你对它们逐一相乘时，
你注意到，每一行都表示查询（query）在各个键（key）上的投影。
因此，当你执行矩阵乘法并对全部结果取 softmax 时，便得到每个查询在所有键上的投影所构成的概率分布。
每一行都将包含
这一点。我不确定是否有人问过：我们为何要除以 DK 的平方根？
所以也可能是 DK，因为矩阵乘法（例如此处的点积运算），
本身就要求 DK 等于 DK。而你实际看到的是，这些点积运算，
随着键（key）和查询（query）维度的增加，该值也会随之增大。因此，你需要对这些点积进行归一化。
这就是为何要除以键（key）维度的平方根。
好的，很好。接着，你对上述全部内容应用 softmax 函数，然后将其与
矩阵 V。我所见到的解释是：将查询（query）投影到键（key）的空间中，
然后将其与对应的价值（value）相乘。因此，该价值即为我们所投影的对应键的表征。
最终，每个查询都得到一个加权后的价值总和。
好的，很好。到目前为止，这讲得通吗？
好的，太棒了。有人提问：你知道“多头机制”是什么吗？所以你说得对，它
并非仅执行一次，而是每次都会执行。你最终得到的是
上述所有操作均并行执行。最终，你将得到每个这样的矩阵。
然后，你按列将它们拼接起来。在此过程结束时，你将获得另一个投影矩阵，称为WO，
该矩阵会将所有这些结果重新投影回嵌入向量的原始维度。
因此，这是一种网络实现基本维度不变性的方法，从而赋予你能力，使你能够
从原始维度返回至原始维度。
有问题吗？是的。
因此问题涉及年龄：每次都能得到相同的结果吗？而且，如果你
重复拼接相同的内容，这会有帮助吗？我理解的问题对吗？
那么，是什么导致了差异？答案在于梯度下降的奥妙。该网络具有一个目标
位于末尾的函数具有自由度。其目标是构建一种表征，以
有助于预测下一个词。因此，它没有动力去复制相同内容或采用
相同机制。正因如此，在实际应用中，你观察到模型会收敛于构建
不同的表示形式，随后可将其拼接起来，再投影为某种有用的内容。
那么，是什么使得你不会得到完全相同的结果呢？什么也没有。也就是说，你并未施加任何
约束条件。但你允许模型采用的学习方式，使其在实际中自然实现了这一效果。
还有其他问题吗？
是的，这是个非常好的问题。我的意思是，通常梯度下降效果极佳。
好的，太棒了。现在我们已经讲解完自注意力层，接下来还有另一个组件
这就是FFM（因子分解机）。我想刚才这里有人提问，关于如何选择隐层的维度，以匹配输入和输出。
所以，当我看到提到“词嵌入”（word embedding）时，
通常其维度小于输入和输出的维度。但在此处，实际上隐层的维度
该层的维度大于输入和输出的维度。其原理在于，你需要为模型提供足够的自由度，以学习到有用的表征。
因此，这是一种使所学特征更加复杂化的方法。
并且仅此而已。好的，很好。而且你并不仅仅
一个编码器模块。实际上，原始论文中采用了 N 个这样的模块，且 N 值很大。
经过全部这些模块后，最终得到一个编码后的上下文，即一组嵌入向量。
这些编码后的嵌入向量中的每一个，都将被输入至 N 个解码器中。因此，整体结构类似于堆叠式架构。
就像由 N 个编码器依次堆叠而成一样，解码器也是由 N 个解码器依次堆叠而成。而最后
编码器的输出表示，正是我们输入到每个解码器交叉注意力机制中的内容。
因此，是的，我们稍后会更详细地讲解这一点。那么，我们究竟如何启动解码过程呢？
因此，你首先输入起始标记（BOS token），本质上是告诉模型：“嘿，我们需要预测下一个词，我们开始吧。”
那么，在最开始时，这个起始标记（BOS token）会发生什么？
你将它输入解码器，然后与编码器类似，解码器中也会进行自注意力（self-attention）计算。
层。正如我之前提到的，自注意力层具有因果性（causal），因此注意力计算仅作用于当前词元及其之前的词元。
因此，对于这个首个BOS词元，你不会看到任何差异，
因为它只会关注自身。但当你需要解码其他词元时，
你将在相对于编码器的注意力位置上存在这一差异。
好的，很好，它会通过自注意力层。然后，如我之前所提到的，
你将进入交叉注意力机制，该机制以这些编码后的嵌入向量作为键（keys）和值（values）输入。
然后，这些查询向量来自自注意力层的输出。
好的，很好。接着，在执行这种交叉注意力之后，你就会像编码器中一样，
拥有一个前馈神经网络（FFN）组件，从而生成更丰富的主存储表示。刚才那里有个问题吗？
不是。然后在最后阶段，你需要对所有这些结束时间执行该操作。而在解码过程的
最终阶段，你需通过一个线性投影层和一个Softmax层，将下一个词的预测结果
转换为覆盖整个词表的概率分布。好的，非常棒。因此，我们了解了如何实现
用于此处下一个词的预测。基本上，你需反复执行这一操作。于是，你就找到了自己的
下一个词元（token）。它本质上是一个完整的独热（one-hot）向量，其中已包含你所需的内容。
接着，你取该嵌入向量，并将其重新输入解码器，继续这一过程。
那你何时停止？
所以，向各位提一个问题：当你遇到 EOS 标记时。是的。没错，正是如此。
好的，很好。通过这一过程，基本上就体现了该原始论文作者所采用的方法。
就像里程碑式论文所做的一样，用于机器翻译。因此，这通常是所展示的典型用例。
有问题吗？
好的，太棒了。就此，感谢大家的关注。

---

## 📖 英文原文

Cool. Hello everyone and welcome to CME 295, Transformers and large language models.
So my name is Afshin and I will be teaching this class with Sherwin who's in the back.
And before I start, I'm just going to introduce ourselves. So we're twin brothers and we actually
had kind of a similar background. So we both went to a school in France called
Saint-Paul-Paris and then we each went our way. So on my end I went to MIT and then Sherwin went
to Stanford to do the CME Masters program. And after that, I guess our industry background is
very similar as well. So I first went to Uber and then Sherwin came to Uber as well and then
Sherwin left to Google and I went to Google. And then very recently I joined Netflix and Sherwin
joined Netflix as well and we've been working on large language models. So yeah, I guess we have
like technical backgrounds and mostly oriented towards LLMs. Okay, so why are we doing this class?
So since 2020, Sherwin and I have been specializing in NLP and we've been giving this class
in the format of a workshop that was done in a yearly basis. So in 2021, 2022, 2023, 2024,
child GPD came in 2022 and suddenly there was a lot of interest for LLMs. And so it's actually
last spring that we started to offer this class as a Stanford course that is now called CME295.
And this is the second instance. So what can you expect from this class? So first of all,
LLMs are basically everywhere now. And I guess our goal here is twofold. So the first one is
to learn about the underlying mechanism that makes all this work. And we're going to see the
transformer, which is the foundational architecture that makes all this work. And then the second
thing is to know how these LLMs are trained and where they are applied. So in case you're still
wondering if this class is good for you, I would say that this class is great for people who just
in general have an interest in this field, either because you wanted to make it your
career goal, if you want to be a research scientist or an ML scientist, or if you want to
develop like a personal project that relies on LLMs to some extent, to just like knowing the
caveats, I guess what works, what doesn't. Or just say if you're in a separate field
and you just want to know how this whole AI, JNAI, LLMs thing works and how you can apply it to your
domain. Okay, so now in terms of prerequisites, I would say that at a very minimum, you should have
some foundations in ML, like basically know whether how a model is trained, what a neural network is,
and also some basics in linear algebra, so basically how matrices are multiplied, for instance.
But even if you have kind of a developing, I guess, competency in these fields, I guess it's fine,
we still be here to help you out. I guess this is like the ideal set of prerequisites.
Cool, so still on the logistics, so this class will be held every Friday from
3.30 to 5.20, and it will be held here.
So this class is two units, and you have the choice to either take it as a letter or a credit, non-credits.
So as you could tell from the setup, we're basically recording this class,
and if you cannot, for some reason, attend this time, this slot, we'll make sure we're driven to
make the recordings available either tonight, like every Friday night or on Saturday.
So in terms of the grades, so what we're doing for this quarter is to have two exams,
so one is the midterm, which will be happening during our fifth instance, which is October 24th.
And then the second exam will be the final exam, which will be held in the week of December 8th,
so the date is still TBD, so we'll let you know.
Cool, so every time we have a lecture, we'll be posting the slides and the recordings on the website,
and in case you're interested, we also have the syllabus in there, so you can know a little bit
what are the topics that we'll be talking about, and the class textbook is the Super Study Guide,
Transformer and LMS, so we have a copy here in case you want to take a look.
So yeah, I guess a lot of the concepts that we have in this class will actually be in the book,
so I guess it's a helpful way to follow this as well.
And also we did some kind of very short condensed version of the school class that we called
the VIP Cheat Sheets, so this one is available on GitHub in case you're interested, and yeah,
also translated into a number of languages now.
By the way, if your language is not there, let us know, and yeah, happy to work on that as well together.
Okay, cool. I think it's the last things on the logistics part, so in terms of announcements,
we'll be posting things on Canvas. In case you have any questions, you can of course reach out to us,
but there is also a tab on Canvas that's called EDD, I'm sure you're familiar.
So you just click on that, just post your question, and then Shervin and I will be responding.
And yeah, I guess to reach out to us, you have this mailing list, or just like,
you know, we're just two, so just fingers.
Cool, so on the logistics, do we have any questions so far? And one thing I forgot to mention
is that given that we're recording this class,
I guess if you're asking a question, it may not be super clear for the viewer what your question was,
so I'm going to make an effort to just repeat your question. It will sound weird, but yeah,
try to not forget. But yeah, so yeah, any questions so far on the logistics?
Yeah.
So the question is whether they're like coding parts in the exams, so the answer is no.
So the exams will purely focus on concepts that we see in class, and actually it's not meant to,
you know, trap you. So I guess if you follow the class, if you know, you see the slides and like
the concepts that we see should be fine. Yeah.
Oh yeah, the question is if you're waitlisted, what do you do? I think, so by experience, you know,
a lot of people will kind of finalize their schedule, some people will drop, some won't.
In case you're still waitlisted, you know, come talk to us, but I'm pretty confident,
you know, it's going to be okay because I think the waitlist right now is like six.
So yeah, things should be fine. Cool. Yeah.
They will be on the websites and we'll make sure to also post it in Canvas.
Yeah. So the question was where the slides and they're on the websites. Cool. Yeah.
So question is on the waiting of the exams. So yeah, there is no homework.
So 50% is midterm, 50% is final and no grades, I mean, no wait are from that.
And in particular, I mean, if this slide is conflicting with something,
just keep in mind that we are recording this. So it's fine if you, if you cannot attend,
let's say, yeah. Sorry.
Oh, is the question that the final is about just a second half of the class?
We've not, we have not written the exam yet, but I think this is something we're thinking of.
So yeah, the final is probably going to be the second half, about the second half of the topics.
Cool. Okay. Long story short, 50% midterm, 50% exam, final exam,
and yeah, it's a fun class. Cool. So with that, I'm going to just slowly start the class.
So another thing that I want to mention was every time we're talking about something,
you will see that at the bottom of the slide, there will be a source. It's mostly for, so first
to credits whatever we're voting, but also for you to kind of dig into those material a little
bit more in case you're interested, because of course we have only like two hours per week
and we're going to have nine or 10 weeks. So there's nowhere near the, you know, enough time for us
to cover everything. And the second disclaimer is you will see that the field is full of
abbreviations. So I myself was completely scared of them when I started, but hopefully by the end
of the class, you will have a mental mapping of what these abbreviations mean, respect to what
they correspond to. So yeah, so if you have that mental mapping towards the end of the class, then
we'll know we did a good job. So with that, let's start. And I guess we will start at the very
high level, because I would just assume that, I guess we're starting from scratch. And we're going
to talk about NLP in general. So NLP is going to be our first abbreviation. So NLP stands for
natural language processing. And it is a field that is around like manipulating texts, just
computing things with text. And at a very high level, can basically classify NLP tasks into three
buckets. So the first bucket is what we call classification. So we have an input text as an
input. And then what we want is to predict something. So one example is you have a movie review, and
you want to predict whether the sentiment is positive, negative or neutral. So that's one
example. You can also have intent detection, just knowing what, for instance, the person
wants to do. So let's suppose you say, I want to create an alarm for tomorrow. So the intent here
is create an alarm. So also to detect the language. So for instance, if you write in French, you want
to detect that text is in French. Topic modeling. The second category is what we call multi-classification.
So we still have a text as input. But this time, we predict more than one thing.
So you have a number of tasks in that bucket as well. So one that is very popular is called
named entity recognition, aka NER. So what that task does is, given an input text,
we want to basically label some specific words, like for instance, identifying whether something
is a location or a time and so on. And then you have some other tasks as well that are a little
bit more on the linguistic side. I think they're less trending now, but I guess 10 years ago,
it was something that people would study a lot. So part of speech tagging, which is about just
figuring out which word is a noun, a verb, etc. Or some parsing related tasks, so dependency
or constituency parsing. And then the last bucket, which is very popular these days,
is the generation bucket. So you have the text as inputs, and you also have text as outputs.
And here the length can be variable, meaning you don't know what the length of your output text will
be beforehand. So here you have several tasks. So for instance, you have machine translation,
so for instance, something in English, and I wanted to let's say German question answering. So
typically, you know, the chat GPT, Gemini that you're using, you know, the system. So you ask a
question and you have a response. And then you have like other tasks as well, like summarization,
you want to summarize an article, let's say, or just generate something. So something can be
generate codes, generate a poem, can also be a lot of things. Cool. So now what we will do
is go through these tasks one by one to just illustrate what people typically handle with.
So we're going to start with the first bucket, which is the classification bucket.
And here we're going to illustrate this with the sentiment extraction task.
So let's suppose we have a sentence, this teddy bear is so cute, we want our model to predict,
you know, this to be a positive sentiment. But typically what you would use is, you know,
datasets that are around sentiment extraction datasets. So I mentioned movie reviews. So this is
IMDB critics, but you also have reviews about products, Amazon reviews, or, you know, tweets.
Now I guess it's called X. So X posts. And the way you would evaluate such outputs would be by
typically using traditional classification metrics. So you have accuracy, which is, you know, how many
what is the percentage of the observations that you correctly predicted.
But you also have two key metrics, which I'm just going to remind, I'm not sure if everyone knows
about them. So one is precision, which is out of all the positive predictions that you made,
which ones were correct. And then the second one is recall. Out of all the true labels,
how many of them did you correctly predict as being positive? And you have this metric called
the F1 score, which basically takes the harmonic mean of precision and recall to just give you one
number. So now you may wonder, you know, why do you need all these metrics? So the short answer
is that sometimes you have tasks and datasets where your classes are very in balance. So for instance,
you can have 99% of your dataset that is positive label, and then only 1% of the dataset, which is
negative. And so here, if you take like a metric like accuracy, it can be very misleading. Because
if you have a model that would predict everything as the majority class, then you would have a great
classifier, but it's not the case. So that's why precision and recall really play a role.
So that's what the first one. Okay, so now let's move to the second category of NLP tasks. So this
one is the multi classification category. So you have an input text, and you predict multiple things.
And we're illustrating this with the NER task, which as I mentioned, is about identifying the
category of given words. And so here, for instance, we want to identify teddy bear as being an entity.
I guess for that, you would use classification metrics, but not at the sentence level, but more
either at the token level or at the entity type level. And by that, I mean, let's suppose you
have a category, let's say location, and you want to know how well you're predicting words in that
category. So you would typically aggregate these metrics as a function of that. Cool.
Okay, let's go to the last category, which is, as I mentioned, the most popular one. So this one is
text in, text out. So I'm illustrating this with the machine translation task, which is around
translating a text from a source language to a target language. So here you have the example with
English to French. So cute teddy bear is reading, nooghsant peluche mignon li. So for that, I guess
it's harder to get data sets because here you need to have pairs of text. So you have a very popular
data set that's called WMT, which stands for workshop on machine translation. And that one
contains a bunch of paired sequences in different languages. So for instance, you have the English,
French, English, German coming from the European Parliament data set, for instance.
Okay, so to evaluate those, to evaluate the performance of your model, it's actually a lot more
tricky because as you can imagine, you can have many different ways to translate something. I'm sure
many of us in the room are bilingual, trial and trailing. So yeah, that's what is making this
hard. So in the past, people have used several rule based metrics to do that. So one that you may
have heard is blue. Blue stands for bilingual evaluation under study. And it is a measure of how
well your translation stands with respect to a reference text. Same story for rouge, which is
actually a suite of metrics, but captures that in a different way. And you will see that the
machine learning community is funny because blue, I'm not sure if you know, French means blue, but
rouge means red. So yes, they try to kind of add some fun in this. But the problem with these metrics
is that you always need a reference text. So you basically need labels. And in practice,
having labels is very cost expensive. It takes a lot of time, a lot of money to get labels.
And we will see later in the class that with the progress that we have made in the LLM space,
or that the community has made in the LLM space, we can actually forego of these reference based
metrics and go towards a more reference free kind of metrics. And we will see that later on.
And then the last metric that I will say that people sometimes use is called
Proplexity. And Proplexity only looks at the probabilities that are out to buy the model.
And it basically quantifies how surprised the model is by its output.
So blue and rouge, the higher the better, the complexity, the lower the better.
And I guess LLMs have been kind of a hot topic since 2022. But actually, the field goes way back,
way before that year. So in the 80s, we'll see it in a second. But there's a class of models that
were actually kind of third of, even in the 80s. And the 90s, we had LLMs that we'll see also in
a second. But the problem was during that time, we didn't have the internet, we didn't have a lot of
compute. And I guess this was one of the limiting factors which prevented these models from like
the models from today from being trained. And then more recently, we've had several advances. So
World2Vec was really one of the kind of pioneering work in just computing meaningful embeddings.
And we'll see it in a second. And then of course, we had the Transformers, which were part of a
paper that was published in 2017, which is basically at the foundation of the models that you see today.
And then these models, they just were scaled up both by compute, but also in terms of the data
that was used to train them. And that's how LLMs were dubbed. And I guess these are more like the
2020s. But yeah, I guess we'll see those. Cool. Any questions on, I guess, the high level?
Cool. Everyone good? Cool. So I guess the first question that I want to ask ourselves is
what we want to do is to have a model that handles text. But models, they understand numbers, they
don't really understand text. So we need to somehow do something with that text to make it more
quantifiable, something that a model can understand. So if you look at a sentence, for instance,
a cute teddy bear is reading, you first need to ask yourself, how can you cut
this sentence to pass it to a model? So this part is called tokenization. And what it entails is
basically cutting the text with respect to some arbitrary unit of text.
So there are several ways of doing this. I guess the first way is doing it completely arbitrarily.
So here, for instance, you would have A that would be one unit of text,
cute would be another unit of text, teddy bear would be another one and so on.
And by the way, the unit of text is called a token, which is why the method is called tokenization.
Another way would be to just separate by words.
But I guess we would have always pros and cons. I guess one of the goals that we want to achieve
is for us to then be able to represent these tokens in a meaningful way.
So one con with doing this at the word level is you will end up with words that look similar,
but that are actually considered as different tokens. And I guess the limitation here is you
will need to compute embeddings for these similar yet different tokens and somehow make
their embeddings similar. So I'll give you an example. So let's suppose I have the word bear
and then you have another word plural form bears. So these two words, they are very similar. Just
one is singular, the other one is plural. If we go ahead with the word level tokenization,
then we will end up with just two different entities, which are basically just considered
as different. Same with run and then runs, you know, variations of verbs. So for that reason,
people have dug into a category of tokenizers that are called subword tokenizers,
which is around leveraging roots of words in order to find where the common roots that we
can find is in these words. For instance, for bear and bears, you would have the bear particle that
would be kind of shared. And so I guess the pro is that you get to leverage the root of the words,
but then the con here is that your sequence would be longer. And we will see why this is a con.
I guess later on, I guess I can give you a preview. So the complexity of these models
is also a function of the sequence length. So the more tokens you have to process,
the more time it would take for your model to run, because it needs to basically process all these
tokens. So that's one con. So pro is it leverages the root of words. Con is it just makes your
sequences longer. Okay, you have a last category of ways of tokenizing things,
which is just going at the character level, just like taking all characters. So here,
I guess you and I, when you write a message, we typically have sometimes misspellings.
And with the sub word way of tokenizing things, you may not be able to recognize the word that has
been misspelled. And this is something that the character level tokenizer can, I guess,
take into consideration. But here, the problem is you have a sequence length that's much, much
longer, which will make your model, I guess, take much more time to process the sequence.
So that's one con. And then the other con is, I guess, when you want to represent each of these
tokens, I guess, it's very hard to know what a representation of a letter really means.
Like, what does the representation of the letter you mean? Very hard.
Cool. So I have just a quick recap. So word level is a super naive way, super simple way of,
I guess, dividing your text into arbitrary units. But then the problem is, as we mentioned,
we do not leverage the root of words. And I did not mention this, but there's a term.
Whenever you cut something, and then at inference time, when you want to make a prediction,
I guess one prerequisite that you have is that you need to have the token
that you saw at training time. You need to have it in your training sets.
And the problem is, let's suppose at inference time, you cut your text into words. And let's
suppose you have not seen a word at training time, you will need to mark it as unknown.
And so this thing is called OOV out of vocabulary.
So luckily, the subword level tokenizer mitigates that problem. So you have
like a lower risk of OOV, but still you can have. And as we mentioned in terms of the pro,
you leverage the root of the words. And then character level is robust to our misspellings
and our casing errors. But the problem is, it makes computations just much slower. And your
sequences would be very, very long, which will also make your inference time much higher.
That sounds good. I guess this is really the foundation of how to handle things with text.
But yeah, it doesn't make sense overall. Cool. Okay. So now, okay, what we did is we took
an input text. What we did is we cut it into parts that are basically tokens.
So in order for our model to understand these tokens, we need to find a representation for
each of them. So here we're going to take a look at this. So that's called word representation or
more, I guess, more correct way it should be token representation. So we want to find a way to
represent each of these tokens. So the simple and naive way to do this would be to just assign
a one hot vector for each word or for each token. So for instance, let's suppose we have a vocabulary
of three tokens, book, soft and teddy bears. We would have, let's say, soft, that is a 100 vector
teddy bear that is, let's say, a 010 vector and book that is, let's say, a 001 vector.
So this is called a one hot encoding OHE, we typically see. So cool. Yeah, this is a way
to represent our tokens. But basically what people want to do is compare these tokens to
basically see which ones are more similar to what other ones. So common similarity measure that
people use is something called cosine similarity. I'm not sure if you have heard of it. So we can
think of it as just seeing what angle these vectors make in the n dimensional space. And
if, I guess they are pointing in the right, in the same direction, then maybe they're similar,
maybe if they're orthogonal, maybe they're kind of independent. And if they're completely opposite,
then maybe they're opposite. That's basically the mental model we want to go into. So the problem is
if you represent your tokens in a one hot fashion, you will end up with all your vectors
being orthogonal to one another. So that's the problem. So ideally what we want is for tokens
that mean the same or similar to basically have a high similarity. And for tokens that are not
similar, like on, like about different things to be more like orthogonal. So here I just,
for illustrative purposes, teddy bears are soft. So you want teddy bear and soft to be,
I guess, with a high similarity. And let's say teddy bear and book, which is kind of independent,
you want them to be closer to zero. So that's what you want. That's what you have with one
hot encoding. And that's what you want. Yeah. Sorry. Oh, I see. The question is why do you
care about the norm? So I guess cosine similarity is actually normalized by norms. So it's that
product. Oh, you mean why did I just put that product here instead of two?
Oh, I see. And your question is why do we not care about the norm?
Cool. I guess the viewers know the question. I guess these measures, they're all, you know,
measures. There are all ways to try to capture these kind of similarity things.
So I guess why do you not care about the norm? I guess it's how people have tried to kind of
quantify that. I guess you will need to see how your vectors are trained and whether the norm
would be indicative of something. I guess the best answer I can give you is, I guess this is a measure.
This is not the perfect measure. Yeah. People may use also that product as a measure. But yeah,
I don't have like a great answer for you. Cool. But as long as you capture, I guess, how these
vectors, they're pointing, I guess typically what you care about is the angle between them.
But yeah, typically you don't really take into consideration the norm.
Cool. Any questions? Any other questions? Yep.
Yep.
Yep.
Yep.
It's a great question. So question is around size of vocabulary and how that would inform the
choice respect to word, subword, and how that changes across languages. It's a great question.
So I would say it really depends, first of all, on the tasks that you're trying to achieve. If your
task is just about one language, you will just take that same language. You typically go with a
subword tokenizer just because of the reasons that we mentioned here. So I guess subwords is
a nice tradeoff between being able to identify words by their roots, like leveraging that,
but also running less into the OOV risk. So in terms of the size, I know that people, they've,
you know, like tried different things. I think typically for English, you would target something
on the order of tens of thousands of vocabulary size. But you know, like nowadays, the models,
they're a multilingual, they're also about codes. So you will see that the vocabulary size now is
sometimes on the order of hundreds of thousands. Okay, so with respect to Chinese, so I guess you
have this, you know, difference in characters that you're using. So for Latin, I guess it's the alphabet
we're all accustomed to, but of course, for the other ones, you'd have something similar, but in,
I guess, the target language character. So yeah, I would say order of magnitude, tens of thousands
for one language, hundreds of thousands if it's like multilingual. Yeah, these are the order of
magnitude that you want to target for. Cool, yeah. Great question. So a question is how do you get
those embeddings? So it's actually the next slide. So we're going to talk about this.
Great. So, okay, so now that we know that the one hot encoding is not a good way to represent tokens,
what we want to do is to learn those embeddings from the data. So I mentioned that there was this,
you know, paper that came out in the 2010s, so I think it was 2013, that was called word to
vex. And the reason why it was so popular is because they showed a very intuitive and interpretable
way of seeing these embeddings, because they were saying something like, okay, king is the queen,
what this is to that, like Paris is to France, what Berlin is to Germany. So there was basically a way
to make sense of the embeddings. So now the question is how did they do that?
So they had two ways of computing these embeddings. So one way was called continuous bag of words,
the other one was called skipgram, but they all rely on the same idea, which is let's just leverage
text that we have and then try to predict something that is part of the text based on,
let's say, the context. So for instance, continuous bag of words, the goal is you take into consideration
the words that are around a given target words, and your goal is to predict that target words.
And skipgram is kind of the opposite, you go from a target word and you want to predict
the words that are around it. So I guess this task is commonly called a proxy task,
because at the end of the day, in this exercise, what we care about is not necessarily to predict
the next word or at least not yet. Our goal is to learn a representation of these words that are
meaningful. And so here, the idea is, if you have a model that somehow knows how to predict,
let's say, the next word, then it means that your model has some understanding of how language works,
which is basically what you want. You basically want an embedding that is reflective of,
I guess, what language is, which is king and queen or similar, Paris and France,
like this is the capital. You want to have these associations embedded in the representation.
And let's go through a very simple example of what that looks like.
So here, in our example, let's suppose that our proxy task is about predicting the next word.
So here, what we take is a very vanilla neural network model, which basically receives a vector
of size V, has some multiplication and a bias term to get like hidden states. And then another set
of multiplications to get our final vector. So here, it's basically a very simple neural network.
So the input is of size V. The hidden layer is of size D, which is typically much smaller than
the vocabulary. So vocabulary is typically like tens of thousands or hundreds of thousands. So D is
typically hundreds, like 768, for instance, is one example of dimension. So it's much, much smaller.
So what we're trying to do is to learn the word representation through this proxy task.
And what we're going to do is try to consider the words as inputs and predict the next word.
So let's go with the first word of the sequence. So by the way, I use token and words interchangeably.
So let's suppose we have the word A, and we want to predict the next word, which is the word Q.
So what we do is we take the word A, we take the one hot encoding representation,
and we pass it through the network. So here, if you're familiar with neural networks,
so here you have, I guess, a multiplication between, I guess, a matrix and this vector.
So you have a hidden state representation, which is a vector of size D. So here, let's suppose it's
0.2 and 0.9. So D equal 2. And then you have, I guess, another pass here. And then you get,
after your softmax, a set of probabilities, which are around seeing what is the next word.
So in this example, we have a vocabulary of size six. So the first word is predicted with probability
0.2, second word 0.4, and then the other words are all 0.1 in this example.
So let's suppose that we want to somehow be able to maximize our prediction to be the second word
of the vocabulary, which is the 0.4. So we basically compare the prediction with, I guess,
0100, which is the representation of the second word of the vocabulary.
And then we do the backprop, we update the weights. I'm not sure if everyone is familiar with that
part, but the idea here is once you obtain a prediction, you compute the loss, so typically
cross entropy, which will determine how far off you are from the true answer. And based on that
difference, you're going to update the weights in order to make your prediction closer to the truth.
So that's what you do. And then you repeat that process and suppose you take the word cute,
which as we said is the second word in the vocabulary. So the one hot
encoding representation is 0100. So you go through that network, you have a hidden state,
like the vector is 0.8 and 0.4, you do that again. And what you want to do is to predict
the next token. And here's teddy bear. And so you see now your model in this example
is predicting the next word to be kind of like uniform, but you want to somehow
maximize the probability for teddy bear. So you go back doing this again and again for all the words.
And at the end of the day, you obtain a model that learns how to predict the next words,
which is basically the proxy task. And what you're going to do is to take the representation
that the model learns, which is the green units. So what happens now is every time you have a word,
you just represent that as one hot encoding representation. And you just multiply this
with these weights and then you obtain the green representation. And that is your word representation.
Does that make sense? Yeah.
Yeah. Great question. Yes. Great question. So the question is about what does V correspond to
and why there's only six? So yes, in this example, we only have six possible words,
which is basically the vocabulary size, just like very kind of a two example, because in
practice, there's many more. So I guess that's one of the challenges with language. So you can
technically have many variations of words, which is why if you take a word level way to divide your
text into tokens, you can end up with the vocabulary that's like very big because you need to account
for all the variations of given words. And the other thing that I want to point out is
let's suppose you have a vocabulary size of six, and it's the six words that you saw at training
time. But what happens is if at inference time, you have a word that you have not seen at training
time. And so the answer for that is typically what people do is they reserve a spot for what they
call an unknown token or out of vocabulary token, which basically can think of it as a bucket for
everything that we were not able to identify. So if let's suppose that inference time, you have
a token that you were not able to identify, they will all take that representation, which is the
unknown token representation. And it's by the way something that I guess the word level tokenizer
has kind of trouble to do because you will have a much bigger chance of having out of vocabulary
tokens. Subword level will have a lower chance. And then character level, I guess you don't have
that problem. Does that answer your question? Yeah. Great question. So first question is
when do you know when you're done? So the thing with the proxy task is when you train your model,
I guess your true objective is to not really learn, I mean in this case, to learn how to predict the
next word. Your objective is to have meaningful representations. But what you can do is to somehow
track the loss function for the proxy test that you're pursuing, but then also taking into consideration
that this is not necessarily your end goal. So I guess one very reasonable way of going about doing
this is just to wait until your model converges. So here what you do is you track the loss as a
function of, so there's this term epoch, just how many times your model sees the training set.
And so you compare these different curves. And when this converges, this is typically like a
good time to stop the training process and just see if that makes sense. Depends on your downstream
task, of course. But that's one. Okay, so your second question, sorry, can you repeat the second
question? Yeah. Yeah. Oh, great question. So the question is how do you know when the generation
stops? I guess like otherwise it will stop, it will never stop. So yeah, exactly. So you have
some spatial tokens. Typically you have end of sequence, end of sequence. So typically when you
have the end of sequence token generated, then it's when it stops. All right. So second question was
what informs the size of the hidden layer? I would say it's a trade off. Because you want
the embedding to be rich enough that it can be informative for your downstream task. So for
instance, if you want to somehow get an embedding of let's say your sentence, and if you want to,
let's say, do a very, very specialist task, super, you know, like with a lot of different outcomes,
maybe you want a vector that recaptures that. So maybe you want a bigger vector. But if you
have like a very simple task, maybe a smaller vector, it makes sense. So I guess the size of your
hidden dimension also impacts the complexity of whatever you're running after. Because of course,
if you have longer vectors, you'll have more computations. So your inference would be probably
more expensive, et cetera. So I guess there's a lot of factors. So just to recap, one is how
complicated your downstream task is. Second one is how sensitive are you with like latency, cost,
all these things. So it's really a trade off. But out there, you would typically see embeddings of
who have hundreds or thousands. Of course, you know, these models, they've been growing. So
number may change. But that's the order of magnitude that you're looking at.
Right. This is indeed empirical. Yeah. I guess you can also rely on what others found
and just go from that. Yeah, but 768 and yeah, like these numbers are things that people typically
did. Yeah. Cool. Yeah.
Yeah.
Yeah. The question is how can you distinguish words that are spelled the same, but in different
contexts. So you're way ahead of me. So this is basically the basics. And we're going to tackle
methods that can tackle these problems of just contextualizing the word in the sentence.
So yeah. So we'll see that in a bit. Cool. Not on time. So I'll try to get moving.
So, okay. So now what we did was see how we could learn representations of tokens.
But I guess you may also want to get representations of sentences or pieces of text.
So one very naive way to do that with what we saw before is to take something like the average
of words, let's say, the word representations. But the problem is you lose a lot of meaning,
you lose the order, you lose, and I guess here, I think you pointed out very well,
the representations that you learn are token specific regardless of where they're at.
So that's why we have a class of models that aim at capturing the sequential nature of how
text appears. So we're going to talk about RNNs, which stands for recurrent neural network.
So what RNNs do is instead of processing words one at a time, what they do is they keep a hidden
representation of the sentence so far, and they consider tokens one at a time.
So as I mentioned before, this technique was actually you introduced like a fair amount of time
ago, so in the 80s. And what this model does is it takes into consideration the order at which
words appeared or tokens appeared. And so in this example, you start the, I guess, processing at
the very beginning of the sentence, you have some dummy hidden states that is called A, typically
noted A or H, it's called a hidden state activation or even sometimes a context vector.
And you have some kind of a module that takes into account the hidden state so far,
and the word at time step T. So here, time step one. So here, what it does is it takes in
the meaning of the sentence so far and takes into consideration the words that is happening now.
And it produces an output vector that here can be used to try to predict the next word. So for
instance, here, we have this hidden state and this representation of the words that then you
have some matrix multiplications in this blue box, and you have an output vector that you try to
train on predicting the next words. And then you keep on doing that by
keeping this hidden state, keeping track of this hidden state. And so you repeat the process.
And I guess the way you would interpret this hidden state is it's a representation of the
sequence process so far. So the good thing with RNNs is now the word order matters.
And you're also able to encode the sentence in a more natural way.
So let's see roughly how it works. So we have the same favorite example, so cute teddy bear is
reading. So you would have the token A, you find the one that includes vector, you pass it through
your network, you compute the hidden states, you try to predict cute. But then you keep track of the
hidden states. And then you input that into another module. And then you also consider the next words.
So you consider not only the word itself, but also the hidden states of the sentence so far,
and you try to predict the next word again, and again and again.
So this is RNN. So RNNs were used for a bunch of tasks, and just like mapping that
to the categories that we saw before. For classification purposes, you can basically
use the hidden states of the last word in your sentence. For instance, if you want to predict
review, like the sentiment of a review, you would take basically the last vector here and try to
project it into the space of the predictions or the labels that you want to predict on. So for
instance, if you want positive or negative, we basically project that vector into that space.
You can do that here. For multi-classification, so you would basically have the representation
of the token of interest, and you would project that. Or for generation, you would basically
process the whole source text and then have kind of a context vector, a.k.a. activation vector,
hidden states at the end of your processing, which will then be used to decode the output
prediction. This is how you would use an RNN for each of these tasks. So the reason why
you have not really heard of RNNs these days is because they had some pros with a lot of cons.
So one of the cons is that the meaning of the sentence is basically solely encapsulated into
this hidden state. So you have this problem of long range dependencies, which basically
like impacts your ability to quote unquote remember what the model saw in the past,
which is why you have another class of models that try to build on RNNs. So this one is called
LSTMs, long short-term memory. And the goal of that extension is to have a way to somehow
keep track of the things that are quote unquote important to remember on top of the hidden
state that we talked about. So here you have A of t, which is your activation,
like basically the sequence so far encoded in there. And then you have another
quantity that you track that is called the cell states. It's going to be noted c here.
So this architecture aims at improving that piece, but I guess it was not perfect either.
But yeah, so that was like the main issue of RNN-based methods, which is that they have this
issue of kind of forgetting what was in the past. So you will see in the literature that this
phenomenon is called vanishing gradients. And the reason why it's called that way, so I know we're
kind of running out of time, but I'm going to just explain that part. So in order for you
to predict, let's say, the last words, you're basically dependent on every hidden state that came before that.
So far so good. And so whenever you want to update the weights of your model to match
the prediction here with the actual prediction, when you do the back propagation,
you somehow need to take into account that the loss, the value here is basically not only a matter
of this computation, but also this computation or this computation that basically happened in a
sequential matter. So you have this kind of, this phenomenon of trying to, I guess, back propagate
through time. But the problem is in practice, when you kind of write that down, so it's a very ugly
formula, but when you write that down, it ends up being a product of a bunch of quantities
that can, so if it's greater than one, then it's exploding. If it's less than one, it's vanishing,
because if you multiply a lot of things that are less than one, it just goes to zero. So I guess
if you have something that you're trying to update that goes to zero, you basically have
trouble just like doing your updates. So that's a high level intuition. This is not the focus of
this class, which is why I'm not going into the detail of these ugly formulas, but I hope you
get the idea that for remembering things from the past, it's not doing a great job because of this
sequential, I guess, characteristic. Does that make sense? Okay, I hope the next thing will make
it more sense, but before that, I'll just recap what we saw. So our goal is to represent text.
So we first started with representing words or tokens, which was what we tried to do with
word 2-vec. And we saw that it was a good way to leverage proxy tasks to learn this representation,
but we had a bunch of limitations. And one of them that you mentioned was that this was not
aware of the context, and also the word ordered didn't count. And so you have this other class
of methods that is able to take into consideration the words, but then they have some trouble keeping
track of things when the sequence gets very long. And you have this problem of vanishing gradients
or long range dependencies. So whenever you see this term, it's basically referring to that.
And also another thing that I have not mentioned, but the computations are very slow.
So when you want to train these models at training time, in order to predict this word,
you basically need to compute all the seed and state before. So when your sequence gets very long,
it just takes a very long time.
So for all of these reasons, for, I guess, what reasons? So for the fact that
the model has trouble remembering things from the past, people have tried having more direct
connections between something and the thing from the past. And this is the idea behind
attention. So what attention does is it tries to have a direct link between what we're trying to
predict and something from the past. So in this example, let's suppose I'm trying to translate
an English sentence into a French one. So here, I guess the input sentence is given,
I'm computing the hidden states, I'm processing words one at a time, this is my traditional
RNN. So AQ Teddy Bear is reading, so here I have a hidden state that I'm then decoding.
And you can imagine that when wanting to generate the next word of my translation,
it would be great if I knew what word I'm trying to predict. Or in other words,
it would be great if I could take a peek at a certain area of the input text. So the idea
behind attention is to have a direct link between what you're trying to predict and things before.
This is the idea behind attention. And so it was introduced in 2014. And yeah,
again, this is trying to kind of solve for these long range dependencies issues.
And so, yeah, this example, we want to do that. And this concept is going to actually be key
for this class. Because we're going to see that the attention mechanism is the thing that is going
to make everything, I mean, most of the things work. And this is actually the main principle
that the transformer paper relies on. So the transformer, which is the core architecture
that we will see in this class, has been introduced, like was introduced in 2017,
in this paper named attention is all you need. So even from the title, you can see that, you know,
the authors wanted to just rely on that on that part. So what the authors tried to do was to move
away from these sequential way of processing the text. And instead let the model just have
direct connections with all parts of the text at once. So that is called self attention.
So they tried that on translation tasks. And they just realized that, you know,
it was giving great results. So back to the example that we're still using acute teddy bear is reading.
Here, what we would say is that in order to compute the representation of the token teddy bear,
we're going to look at all the other tokens in the sequence at once.
And directly with direct links. So I guess back to your question. Here we would have a
representation of teddy bear that would be unique to the context that it is part of.
So back to your question about river bank and robbing a bank, like here the bank would have
different representations. So this is the idea. I guess does the idea roughly make sense?
And again, this is called the self attention mechanism.
But how am I doing on time? Okay. Cool. So this is the idea. So now I'm going to just
introduce another set of ideas, which is more terminology, but it's going to be very important.
So when you want to express something in terms of something else, we use the words key, sorry,
query key and value QK and V. So in this example, our goal is to figure out
what other tokens is the query teddy bear more similar to. So here the question is,
okay, you have a query and you want to see what other tokens are most similar.
And so what you're going to do is to look at all the other tokens, which are basically composed of
keys and values. So we're going to compare the query to the key to quantify how similar
your query is to the given key and take the corresponding value.
So we'll see that in this example. So let's suppose you want to express teddy bear in terms of
everything else. What you're going to do is you're going to take the query teddy bear and you're going
to compare that query with all the other keys to see which elements is more similar and then wait
to more similar ones and take their associated value. So that's a very high level idea of
is how these things are. Of course, we're going to see exactly how they work, but that's the general idea.
Okay, cool. And speaking of query and key and value, we will also see that one benefit of
expressing things this way is that we can express doing this self-attention computation across the
whole sequence in a matrix format. And GPUs love matrices. So it's really like made for the hardware
that we have. And I guess what I mentioned here can be expressed in a form of softmax
of the query and the key. It's basically a way to get some kinds of weights of which values will
be more important. So for instance, if a value is more important, you have bigger weights and
another one less important, you have a smaller weight and you basically multiply that by the value.
So don't worry, we'll have a detailed example after. So if it still feels very, you know,
high level fuzzy, don't worry, we'll have a detailed walkthrough. And yes, so this is how it works.
Okay, cool. Any questions on how self, what self-attention is? Yeah.
Great question. So the question is, what is value? What is key? I guess how do you get those? What
do they mean? So first of all, I just want to say that these quantities, they're learned.
So you are not fixing them. But from an interpretation standpoint, you can interpret
that the key is there for you to figure out which one is most similar to the query. And the value is
the actual value that is associated with that with that element. So here, you will have something like
you want to express this in terms of all the values. So the weights in your weighted average
will be basically the dot product between basically between the query and the key.
And the value will be the actual vector that we use. But again, these things are learned and
there's something I've not mentioned, but you mentioned it correctly. So we're going to actually do
projections to obtain these quantities. And these projections are actually learned by the model.
That's good. Okay, cool. So with that, we have 15 minutes to talk about the architecture.
Okay, so
at a very high level, in order to make the self-attention mechanism happen,
the authors propose an architecture that is composed of two parts, an encoder, which is on
the left side, and a decoder, which is on the right side. So the application that they have
is translation. So what we'll go through the encoder is the input text in your source language.
And what is going to go through the decoder is the target language that you're predicting.
So the high level idea is you're going to compute meaningful embeddings from your input text
by passing them through the encoder. And you want that self-attention mechanism to apply,
meaning you want to compute representations of each token as a function of others.
And you do that by using a layer called the attention layer. So multi-head,
attention layer, but multi-head is just doing this computation in different ways to just allow
the model to learn different representations or different projections. But the idea here is
you're going to input your input text, and all the tokens in your input text
are going to attend to one another. So for instance, a cute teddy bear is reading,
you're going to compute the representation of all the tokens in this text, basically as a
function of others. And you're going to do that with the encoder. So here with the multi-head
attention, and then you have a feedforward layer, which is just to kind of let the model learn
another kind of projection. And what you're going to obtain at the end of your encoding process is
rich representations of the tokens from the input sentence.
So far so good. But now your goal is to actually translate the input sentence. So what you're going
to do is to start your translation with, let's suppose, the beginning of sentence token,
it's your first token. And what you're going to do is use all the representations from your input
sentence in order to figure out what to predict next. So this, what I just said, is the cross
attention layer, which is the one that is the second store. This one, which basically,
you know, you see, I'm not sure if you see the arrows, but there are two arrows coming from the
encoder, one arrow coming from the decoder. Can anyone tell me what the error from the decoder
represents? Is it query, key, or value?
Yes, there is one over three, thirty, three percent chance. Who wants to try? Is the key? Okay.
Hmm. Query. Okay. So the way to think about it is you're trying to ask yourself,
what are the words from the input that matter? Right. So basically, you want to know, given
your query, what are the elements from the input that matter? So here, this arrow is indeed the
query, because this is the thing that you want to figure out. And the keys and values are actually
coming from the encoder, which are basically coming from the input sequence. And then you have
another attention layer, which is this one. And that one is trying to figure out what other
tokens of the output sentence that you're decoding is going to be useful to predict the next token.
So let's suppose you, you know, start decoding and you say,
en nous sans pollution, which is in French, to predict the next word, you want to basically
figure out where the tokens translated so far, they are going to be useful to predict the next
word. So this is what this attention layer is about. And it's called masked, because it only looks
at the tokens translated so far. It does not look at tokens that were not translated, because,
of course, they were not translated. So there's no way, like on the right side of the, of the token
that you're trying to predict. Cool. So at a very high level, you have this attention layer,
which is present in the encoder, which is present in the decoder, but it has several, I guess,
use cases. So the attention layer here aims at computing embeddings from the input sentence
as a function of themselves. And then the ones from the decoder, so the first one, the masked
self attention layer aims at expressing something as a function of everything that has been decoded
so far. And the second one, the cross attention layer tries to express things as a function of
what has been seen in the inputs. So here, given that you are having direct links to different
tokens, you don't have this sense of order, right? Because in the RNN, you were basically expressing
things, you know, one at a time. So you had some sense of the word order, but here you don't have
it because it's like a direct link, which is why you have position encodings,
which are there to inform on the position of the word in the sequence. So we're not going
to dig into that today, but I just want to call that out. So at a very high level, and we're going
to see this in the detailed example, what we do is in order to translate a sentence from
source language to target language, we're first going to tokenize the text, so you know,
dividing into arbitrary units, we're going to learn an embedding for these tokens.
So this is what the input embedding is about. Then we're going to add some encoding with respect
to the position. We're not going to talk about it today, but just go to notes. And then we go to
the encoder. So the encoder tries to figure out how to express things as a function of other things
from the inputs. So it does that in the multi-head attention layer. And then it goes to a feed for
all neural network, which is just a way to just project the vectors to just like have some more
degrees of freedom to learn things. And then once you have these representations from the inputs,
you're then going to start your translation. So you start with the BOS token. And what you're
trying to do is figuring out what the next word is. So you're going to see, okay, what are the
words that were translated so far that are useful for a translation? So this is what the masked
multi-head attention layer does. And then you have another attention layer, which is about
expressing things as a function of what was in the inputs, which is the cross attention
layer over there. And then you have a feed for all neural network to again give some more degrees of
freedom. And at the end of the day, you have a vector that you then go through softmax.
And it just is a way for you to guess what is the next words. So you have a vector of size,
vocabulary size. And you're going to use these values to determine what is your next word.
Easy, right? Any questions on this?
Yeah.
All right. That's a great question. The question is, what does head mean?
So I guess I went too fast. I kind of ignored that part. But when you do the attention,
self-attention computation, you basically make queries interact with keys and then take the
corresponding value. But nothing prevents you from doing that several times.
So the term head is given to the projection matrices that you use to obtain the query key and value.
And when you have several heads, what you're doing is you're allowing your model to learn
different projections. So it's basically an additional degree of freedom for your model to
learn different associations between your vectors. So it's a great question.
So typically, it will be noted lowercase h, number of heads. And this is what this corresponds to.
Does that answer your question? Cool. Very cool.
Okay. We have a lot to discuss. But here I had a slide actually for this. So this is the
multi-head that you are mentioning. So we're basically running the self-attention
computation several times in parallel, again, with different projection matrices that
the model learns. So in case you have a computer vision background, it is similar to
having multiple filters in your convolution. So it's very similar idea. But I guess it's different here.
So the question is, are the projections different? So we're not typically not constraining things.
We're just letting the model learn. But in practice, it just tends to learn different ways of saying
the same thing. So yeah, typically, there is no constraint. Of course, you have papers that dig
into how about if you change this, but typically, you don't have any constraint.
Cool. Great. I will just mention one trick, another trick that transformer
authors use. So it's called label smoothing. Who has heard of label smoothing?
Okay. So one new thing here is in NLP, when you want to predict what comes next,
there's speaking more than one way. Like when you say what a great day, what a great lecture,
what a great book, what a great... There's always multiple choices. Like there's more than one way
of filling that gap. So label smoothing is a technique that tries to intuitively address that.
And what it does is instead of saying, predict this word 100%, there's no other words.
What it does is it says, okay, predict this word, but there's a chance it's not this word.
And in practice, what it does is it takes the one hot encoding and instead of saying it's
100, that you need to predict, it says it's actually one minus epsilon and then epsilon over
the minus one, I guess, is you're trying to predict. So in practice, it's a method that
tends to make your model be more unsure. Like it would be less sure about this prediction because
you always tell it, okay, try to predict this, but actually it's possible it's not the correct value.
But in practice, the authors see that it tends to improve metrics like blue, which is a kind of
proxy metric for translation tasks. So yeah, I think this method is like pretty general for NLP.
So yeah, it's a good one to know. And with that, I think there's about 20-ish minutes left. So
Sherwin is going to walk you through an end-to-end example. And with that, you...
Yeah.
The loo... Oh, you? So I guess here you can think of this as something, I guess some quantity. It's
not defined. So some quantity. And yeah, the delta is like the one hot, if you want.
Yeah. Something like this. Yeah, it can also be a constant. Yeah. Yeah.
So question is, is there a relation with exploring exploits? It's an interesting one.
So why would softmask give it for free, by the way?
Right. But I guess it was still... So I guess at the end of the day, what you're trying to do
is to compare your prediction with respect to the label. So I guess the question here is,
do you want to compare with 1, 0, 0, 0? Or do you want to compare with something that is not 1,
0, 0? So I guess to softmask does not allow you to do that.
Exactly. Yes. So I'm not sure if this was super clear, but this is actually the label. So
what we're trying to predict is not 1, 0, 0, but we change the label in a way that makes the model
I guess predict something as less sure, I guess. Cool. Thanks. And with that, yeah, Sherwin.
Okay. Great. Thank you, I've seen. And yes, so we saw basically how the transformer worked.
And now we're going to piece it all together with one specific example.
Okay. Great. So let's take our favorite example again. So acute teddy bear is reading, and then
we'll go all together through each step. So first we start with tokenization.
So as we said, we can use any arbitrary decomposition to decompose this into tokens.
And then as someone mentioned, you need to have some way to indicate the start and the end of a
sequence. So typically this is done with the BOS and EOS tokens. So you add them.
Okay. So now let's focus on the composition of each token representation.
So you have its embedding that is learned. And then as I've mentioned, in order to have an idea of
what is the position of the words or the token, I should say, as part of the sequence, you have
some added information that is in the form of a position embedding. And here the original paper
uses the convention of some signs and cosines that it adds additively to the representation.
So it's like an element-wise addition. Okay. Great. So now you have the position aware
embedding for your token. And you repeat that for each of your tokens. Okay. So now you can see
all of these embeddings in the format of a matrix, which is of size D model, which is the
size of your embeddings. And then the other dimension is the length of the sequence.
So typically N. So that makes sense so far. Any questions on the inputs? Okay. Great.
So now we will send this representation through the encoder. Okay. So as I've said,
you have this concept of self-attention. And the way you perform self-attention is that you take
this input and project it on three spaces. So you project it to the space WQ, you get queries.
You project the same embeddings into space WK, you get keys. And you do the same for values,
you get your values. And then WQ, WK, and WV are learned by the model. They're basically projection
matrices. So far so good. Okay. So now with all of that in mind, you can apply the formula that
Afshin mentioned, that is the self-attention formula, which is softmax of QK transpose over
square root of DK times V, which gives you another matrix out of all of this.
So that's the first step. Now let's pause for a second and look at how this computation is done
in practice and what every step means. So let's look at Q. When you compute Q,
that basically you project your embeddings into that space. What do you obtain? You obtain a
matrix where each row represents a given query. When you say K transpose, it's basically the
same kind of matrix, but transposed where each column represents the key representation of each
token. Now let's mix them together with the matrix multiplication. So when you multiply each of them,
you see that each row represents the projection of the query over each key.
Such that when you take the matrix multiplication and get the softmax of all of this, you get a
probability distribution of the projection of the query over keys for each query. Each line will have
this. I don't know if anyone asked the question regarding why do we scale by square root of
DK. So it could be DK as well because matrix multiplication, like the dot product here,
enforces the fact that DK equals DK. And basically what you see is that these dot products,
as the dimension of key and queries grows, it will tend to grow as well. So you want to normalize
these dot products. And this is why you divide by square root of the dimension of keys.
Okay, great. And then now you have your softmax of all of this. And then you multiply it with the
matrix V. And this is what I've seen explained as having the query projected on the space of keys
and then multiply it by the corresponding value. So the value is the representation of the corresponding
key that we project on. So you end up with the weight sum of values for each query.
Okay, great. Does that make sense so far?
Okay, awesome. And someone asked, you know, what is the multi-head stuff? So you are right. It's
not just single one, one time that it's done is actually done each time. And what you obtain is
like all of that is done in parallel. And at the end, you obtain each such matrices. And you
concatenate them with respect to the columns. And at the end of this, you have another projection
matrix that you call WO that will project all of these back to the original dimension of embeddings.
So it's a way for a network to basically have a dimension invariance way to bless you, to go from
like the original dimension back to the original one.
Any questions? Yep.
So the question is regarding age, is it possible to get the same result each time? And if you
concatenate the same thing, you know, will it be helpful? Did I get the question right?
So what makes it different? So it's the magic of gradient descent. So the network has an objective
function at the end, it has degrees of freedom. Its incentive is to build the representation that
will be helpful to learn the next word. So it doesn't have an incentive to copy the same thing or do
the same mechanism. And this is why in practice, you see the model converge towards building
different representations that it can then concatenate and then project into something useful.
So what makes it such that you don't have the same thing? Nothing. Like you don't have any
constraints. But the nature of the learning that you let the model have makes it do so in practice.
Any other questions?
Yeah. And that is a great question. I mean, it's like typically gradient descent does wonders.
Okay. Great. So now that we have gone through the self-attention layer, you have another component
that is the FFM. And I think there was a question just here regarding how to choose the dimension of
the hidden layer with respect to the input and outputs. So when I've seen mentioned word to vex,
typically you have a smaller dimension than the input and outputs. But here, actually, the hidden
layer is of a bigger dimension than input and outputs. And the rationale for that is that you
want to have enough degrees of freedom for the model to learn useful representations. So it's a
way to complexify the features that you learn. And just into. Okay. Great. And you don't have just
one encoder module. You have actually N of them, big N in the original paper. And at the end of all
of this, you have an encoded context to where set of embeddings. And then each of these set of
encoded embeddings will be those that will be fed to the N decoders. So you have like a stacked
like succession of N encoders, you have a stacked succession of N decoders. And the last
representation of the encoder is what we feed to the cross attention of each decoder.
So yeah, we're going to see that more in detail. So how do we even start the decoding process?
So you start with the BOS token, basically saying to the model, you know, hey, we need to predict
the next word, you know, let's start. So what happens to the BOS token at the very beginning?
So you feed it to the decoder and then similarly as before for the encoder, you have a self attention
layer. And as I've mentioned, the self attention layer is causal. So the attention will be done
on the same token and the tokens that precede it. So on this first BOS token, you don't see a difference
because it will just attend to itself. But when you have other tokens that you want to decode,
you will have this difference in where you attend with respect to the encoder.
Okay, great goes through the self attention layer. And then you have what I mentioned to be
the cross attention that takes as keys and values these encoded embeddings as inputs.
And then the queries are those of the that come out of the self attention layer.
Okay, great. And then once you do this cross attention, you have just like in the encoder,
an FFN components that's a main store representation richer. Was there a question there?
No. And then at the very end, so you do that all of that end times. And at the very end of the
decoding process, you have a linear projection and a softmax layer to turn the prediction of the
next word into a probability distribution over the vocabulary. Okay, great. So we saw how to do
that for the next word here. And basically, you do that again and again. So you have found your
next token. And then which is like one whole one hot, basically, including of what you want.
And then you take that embedding and then put it back in the decoder and continue this process.
And when do you stop?
So question for you all. When you hit the EOS token. Yeah. Yeah, exactly.
Okay, great. And with this process, it's basically how the authors of this original
like landmark paper did machine translation. So this is typically the use case that was presented.
Any questions?
Okay, awesome. And with that, thank you for your attention.