# 콘서트 매일 홍보 시리즈: 게시 일정 + 캡션 (승인용 원본)
INFO = "【제5회 로즐린 크리스마스 콘서트 「낯선 땅, 거룩한 밤」】\n12.20(주일) 오후 6:30 · 로즐린한인교회 본당\n108 Warner Ave, Roslyn Heights, NY 11577\n전석 초대 · 누구나 환영 · 공연 후 다과"
TAGS = "#로즐린한인교회 #로즐린크리스마스콘서트 #낯선땅거룩한밤 #크리스마스음악회 #성탄음악회 #롱아일랜드한인 #뉴욕한인 #ChristmasConcert"
EN = "Roslyn Christmas Concert “A Strange Land, A Holy Night” · Sun, Dec 20, 6:30 PM · Roslyn Korean Methodist Church, 108 Warner Ave, Roslyn Heights · Free admission, all are welcome."
CHG = "※ 프로그램은 사정에 따라 바뀔 수 있습니다. Program subject to change."
def cap(body, extra_tags="", en="", change=False):
    e = f"{en}\n" if en else ""
    c = f"\n\n{CHG}" if change else ""
    return f"{body}{c}\n\n{INFO}\n\n{e}{EN}\n\n{TAGS}{(' ' + extra_tags) if extra_tags else ''}"

POSTS = [
 ("2026-12-02-S1","2026-12-02T13:00:00-05:00","12/2(수) 오후 1:00","스토리","create_story","SAVE THE DATE 12.20",None),
 ("2026-12-04-S1","2026-12-04T13:00:00-05:00","12/4(금) 오후 1:00","스토리","create_story","D-16 같이 갈 사람",None),
 ("2026-12-05-1","2026-12-05T20:00:00-05:00","12/5(토) 오후 8:00","카루셀 6장","create_carousel_post","이야기 지도: 다섯 장면",
  cap("다섯 장면, 한 편의 이야기.\n\n낯선 도시의 겨울밤에서 시작해\n바다를 건너온 사람, 낯선 땅에서 만난 사람들을 지나\n참된 사랑 임마누엘, 그리고 은혜와 평강까지.\n배우의 나레이션이 노래와 노래 사이를 잇습니다.\n\n저장해 두면 공연 날 흐름을 따라가기 좋습니다.", "#프로그램", en="Five scenes, one story: from a winter night in a strange city to grace and peace, told in music and narration.", change=True)),
 ("2026-12-06-S2","2026-12-06T13:00:00-05:00","12/6(주일) 오후 1:00","스토리","create_story","D-14",None),
 ("2026-12-07-1","2026-12-07T20:00:00-05:00","12/7(월) 오후 8:00","카루셀 2장","create_carousel_post","테너 박종현",
  cap("메트에서 노래하는 테너가 우리 교회에 옵니다. (진짜로요)\n\n테너 박종현 Jonghyun Park\nThe Metropolitan Opera 린드만 영아티스트 프로그램 1년 차로, 이번 시즌 「The Magic Flute」로 메트 무대에 데뷔합니다. 서울대학교와 Yale University에서 성악을 공부했습니다.\n\n“a ravishingly beautiful, note-perfect performance” – San Francisco Chronicle", "#테너 #박종현 #MetOpera", en="Tenor Jonghyun Park, a Lindemann Young Artist at The Metropolitan Opera making his Met debut this season in The Magic Flute, joins us on Dec 20.")),
 ("2026-12-08-1","2026-12-08T20:00:00-05:00","12/8(화) 오후 8:00","카루셀 3장","create_carousel_post","소프라노 송가은 · 성주희",
  cap("밤하늘보다 높은 음. (고음 주의: 샹들리에는 무사합니다)\n\n콜로라투라 소프라노 송가은 Gaeun Song\nOpera Index Competition 입상, Korngold 「Die stumme Serenade」 미국 초연 Louise 역. 서울대학교 졸업, Mannes School of Music 석사과정.\n\n소프라노 성주희 Juhee Sung\nSeoul Arts Center 「Die Fledermaus」로 오페라 데뷔, Korea Herald Music Competition 2위. 한국예술종합학교 졸업, Mannes School of Music 석사과정.", "#소프라노 #오페라", en="Meet our sopranos: coloratura soprano Gaeun Song (prize winner, Opera Index Competition) and soprano Juhee Sung (2nd Prize, Korea Herald Music Competition), both at Mannes School of Music.")),
 ("2026-12-09-1","2026-12-09T20:00:00-05:00","12/9(수) 오후 8:00","카루셀 4장","create_carousel_post","앙상블 메누하: 피아노 트리오",
  cap("피아노, 바이올린, 첼로. 앙상블 메누하가 함께합니다. (첼로는 자리를 하나 더 차지합니다)\n\n피아노 양지혜 Jihye Yang · Mannes School of Music, Carnegie Hall · Alice Tully Hall 연주, 글로리아 찬양대 반주자\n바이올린 진찬희 Chanhee Jin · Juilliard Pre-College 전액장학생, 2025 Juilliard Pre-College Concerto Competition 우승\n첼로 진은애 Eunae Jin · Curtis Institute of Music Artist Diploma, The Juilliard School 석사, Carnegie Hall · Kennedy Center 연주", "#앙상블메누하 #EnsembleMenuha #피아노트리오", en="Ensemble Menuha brings a piano trio: Jihye Yang (piano), Chanhee Jin (violin) and Eunae Jin (cello).")),
 ("2026-12-10-1","2026-12-10T20:00:00-05:00","12/10(목) 오후 8:00","이미지 1장","create_image_post","음악 + 연극",
  cap("노래와 노래 사이에 이야기가 있습니다.\n배우의 나레이션이 장면을 열고, 노래가 그 마음을 이어 갑니다.\n배우 김신실 · 연출 박문수\n\n손수건은 각자 준비해 주세요.", "#음악극 #연극", en="Not just a concert: live narration and stage direction weave the songs into one story.")),
 ("2026-12-11-1","2026-12-11T20:00:00-05:00","12/11(금) 오후 8:00","이미지 1장","create_image_post","유튜브 생중계 안내",
  cap("멀리 계셔도 같은 밤.\n한국의 가족, 다른 주의 친구, 감기 걸린 집사님까지 교회 유튜브로 함께 보실 수 있습니다.\n\nYouTube @roslynkoreanmethodistchurch\n12월 20일 주일 오후 6:30 (뉴욕) · 한국 12월 21일 월 오전 8:30\n\n한국에 계신 가족에게 이 게시물을 보내 주세요.", "#생중계 #유튜브", en="Can’t make it? Watch live on YouTube @roslynkoreanmethodistchurch.")),
 ("2026-12-12-1","2026-12-12T20:00:00-05:00","12/12(토) 오후 8:00","이미지 1장","create_image_post","이 공연의 메시지: 임마누엘",
  cap("바다를 건너 낯선 땅에 온 우리.\n그 외로움 속에 이웃이 있었고,\n그 모든 밤에 임마누엘 하나님이 함께 계셨습니다.\n\n「낯선 땅, 거룩한 밤」이 들려드릴 이야기입니다.", "#임마누엘 #이민자의성탄", en="We crossed the sea to a strange land. In the loneliness there were neighbors, and in every night God was with us. Immanuel.")),
 ("2026-12-13-S1","2026-12-13T10:00:00-05:00","12/13(주일) 오전 10:00","스토리","create_story","주일 예배 초대",None),
 ("2026-12-13-1","2026-12-13T20:00:00-05:00","12/13(주일) 오후 8:00","이미지 1장","create_image_post","D-7",
  cap("D-7. 다음 주일 저녁, 교회에 불이 켜집니다.\n합창, 오페라 싱어, 연극, 그리고 공연 후 다과.\n\n달력에 동그라미 치셨나요? 같이 올 분에게 이 게시물을 보내 주세요.", en="One week to go.")),
 ("2026-12-14-1","2026-12-14T20:00:00-05:00","12/14(월) 오후 8:00","이미지 1장","create_image_post","친구에게 보내는 초대 카드",
  cap("이 카드를 받으셨다면, 같이 가고 싶다는 뜻입니다.\n거절하기 어렵게 만들었습니다. (다과도 있어요)\n\n같이 가고 싶은 분에게 이 게시물을 DM으로 보내 주세요.", "#초대", en="If someone sent you this, they’d love to go with you. Share it with a friend.")),
 ("2026-12-15-1","2026-12-15T20:00:00-05:00","12/15(화) 오후 8:00","이미지 1장","create_image_post","음악감독 진요셉",
  cap("「낯선 땅, 거룩한 밤」 음악감독 진요셉 Joseph Jin.\n바이올리니스트이자 지휘자. 서울대학교와 Mannes School of Music에서 공부했고, 2022년부터 로즐린 글로리아 찬양대를 이끌고 있습니다. Carnegie Hall, Alice Tully Hall, Suntory Hall 등에서 연주했습니다.\n\n연습 끝나면 다과부터 챙기는 지휘자입니다.", "#음악감독 #지휘자", en="Music Director Joseph Jin, violinist and conductor, has led the Roslyn Gloria Choir since 2022.")),
 ("2026-12-16-S1","2026-12-16T13:00:00-05:00","12/16(수) 오후 1:00","스토리","create_story","D-4 생중계",None),
 ("2026-12-16-1","2026-12-16T20:00:00-05:00","12/16(수) 오후 8:00","카루셀 2장","create_carousel_post","담임목사 초대의 글",
  cap("하늘에는 영광, 땅에는 평화.\n“지극히 높은 곳에서는 하나님께 영광이요 땅에서는 하나님이 기뻐하신 사람 중에 평화로다” (누가복음 2:14)\n\n“단지 음악회가 아닌 찬양을 통한 예배로, 우리를 구원하신 하나님의 놀라운 사랑에 감사하고 찬송하며 예수 그리스도께 경배드리고자 합니다. 예수 성탄의 축복이 여러분의 모든 가정에 충만하시기를 바랍니다.”\n담임목사 김사무엘", "#성탄 #초대")),
 ("2026-12-17-1","2026-12-17T20:00:00-05:00","12/17(목) 오후 8:00","이미지 1장","create_image_post","English: Concert for Our Neighbors",
  "You are invited to a Christmas concert for our neighbors.\n\nChoir, opera singers and theatre, songs woven into one story: from loneliness in a strange land, through the love of neighbors, to the joy of Christmas.\n\nSunday, December 20, 6:30 PM (doors at 6:00)\nRoslyn Korean Methodist Church\n108 Warner Ave, Roslyn Heights, NY 11577\nFree admission · All are welcome · Refreshments to follow\nAbout 80 minutes, no intermission. Also streamed live on YouTube @roslynkoreanmethodistchurch\n\n이웃 미국인 친구에게 이 게시물을 보내 주세요.\n\n#RoslynHeights #LongIsland #ChristmasConcert #FreeConcert #LongIslandEvents #NassauCounty #로즐린한인교회 #로즐린크리스마스콘서트"),
 ("2026-12-18-1","2026-12-18T20:00:00-05:00","12/18(금) 오후 8:00","카루셀 2장","create_carousel_post","처음 오시는 분께 Q&A",
  cap("처음 오시는 분께, 이것만 알면 됩니다.\n\n언제? 오후 6시부터 입장, 6시 30분 시작\n얼마나? 약 80분, 인터미션 없이\n표는? 필요 없습니다. 전석 초대, 헌금은 자유\n끝나고는? 아래층에서 다과\n못 가면? 교회 유튜브 생중계\n\n드레스 코드는 하나, 따뜻하게.", en="First time? Doors open at 6:00 PM, concert at 6:30 PM, about 80 minutes with no intermission. No tickets needed; refreshments downstairs afterward.")),
 ("2026-12-19-S1","2026-12-19T13:00:00-05:00","12/19(토) 오후 1:00","스토리","create_story","D-1",None),
 ("2026-12-19-1","2026-12-19T20:00:00-05:00","12/19(토) 오후 8:00","이미지 1장","create_image_post","내일입니다",
  cap("내일입니다.\n낯선 땅에서 맞는 가장 따뜻한 밤, 함께해요.\n\n오전 11시 성탄 축하 주일예배, 저녁 6시 30분 크리스마스 콘서트. 내일은 성탄을 두 번 축하하는 날입니다.", en="Tomorrow! Christmas Sunday Worship at 11 AM and the Christmas Concert at 6:30 PM.")),
 ("2026-12-20-S1","2026-12-20T10:00:00-05:00","12/20(주일) 오전 10:00","스토리","create_story","당일: 성탄을 두 번 축하하는 날",None),
 ("2026-12-20-S2","2026-12-20T13:00:00-05:00","12/20(주일) 오후 1:00","스토리","create_story","당일: 오늘 저녁 6:30",None),
]
