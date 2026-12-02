# 콘서트 매일 홍보 시리즈: 게시 일정 + 캡션 (승인용 원본)
INFO = "【제5회 로즐린 크리스마스 콘서트 「낯선 땅, 거룩한 밤」】\n12.20(주일) 오후 6:30 · 로즐린한인교회 본당\n108 Warner Ave, Roslyn Heights, NY 11577\n전석 초대 · 누구나 환영 · 공연 후 다과"
TAGS = "#로즐린한인교회 #로즐린크리스마스콘서트 #낯선땅거룩한밤 #크리스마스음악회 #성탄음악회 #롱아일랜드한인 #뉴욕한인 #ChristmasConcert"
EN = "Roslyn Christmas Concert · Sun, Dec 20, 6:30 PM · Roslyn Korean Methodist Church · Free admission"
def cap(body, extra_tags=""):
    return f"{body}\n\n{INFO}\n\n{EN}\n\n{TAGS}{(' ' + extra_tags) if extra_tags else ''}"

POSTS = [
 ("2026-12-02-S1","2026-12-02T13:00:00-05:00","12/2(수) 오후 1:00","스토리","create_story","SAVE THE DATE 12.20",None),
 ("2026-12-04-S1","2026-12-04T13:00:00-05:00","12/4(금) 오후 1:00","스토리","create_story","D-16 같이 갈 사람",None),
 ("2026-12-05-1","2026-12-05T20:00:00-05:00","12/5(토) 오후 8:00","카루셀 6장","create_carousel_post","이야기 지도: 16곡, 다섯 장면",
  cap("16곡이 한 편의 이야기로 이어집니다.\n\n낯선 도시의 겨울밤에서 시작해\n바다를 건너온 사람, 낯선 땅에서 만난 사람들을 지나\n참된 사랑 임마누엘, 그리고 은혜와 평강까지.\n배우의 나레이션이 노래와 노래 사이를 잇습니다.\n\n넘겨서 장면마다 어떤 노래가 나오는지 미리 보세요. 저장해 두면 공연 날 프로그램북 대신 쓰셔도 됩니다.", "#프로그램")),
 ("2026-12-06-S2","2026-12-06T13:00:00-05:00","12/6(주일) 오후 1:00","스토리","create_story","D-14",None),
 ("2026-12-07-1","2026-12-07T20:00:00-05:00","12/7(월) 오후 8:00","카루셀 2장","create_carousel_post","테너 박종현",
  cap("메트에서 노래하는 테너가 우리 교회에 옵니다. (진짜로요)\n\n테너 박종현 Jonghyun Park\n메트로폴리탄 오페라 린드만 영아티스트 프로그램 1년 차로, 이번 시즌 「마술피리」로 메트 무대에 데뷔합니다. 서울대학교와 예일대학교에서 성악을 공부했습니다.\n\n“a ravishingly beautiful, note-perfect performance” – San Francisco Chronicle\n\n12월 20일에는 Esta Noche, Nessun Dorma, 그리고 피날레 O Holy Night를 부릅니다.", "#테너 #박종현 #MetOpera")),
 ("2026-12-08-1","2026-12-08T20:00:00-05:00","12/8(화) 오후 8:00","카루셀 3장","create_carousel_post","소프라노 송가은 · 성주희",
  cap("밤하늘보다 높은 음. (고음 주의: 샹들리에는 무사합니다)\n\n콜로라투라 소프라노 송가은 Gaeun Song\nOpera Index Competition 입상, 2026년 Korngold 「Die stumme Serenade」 미국 초연 Louise 역. 서울대학교 졸업, 메네스 음대 석사과정.\n12.20 무대: Nos Galan · Doll Song\n\n소프라노 성주희 Juhee Sung\n예술의전당 「박쥐」로 오페라 데뷔, 코리아헤럴드 음악콩쿠르 2위. 한국예술종합학교 졸업, 메네스 음대 석사과정.\n12.20 무대: Mozart – Papageno & Papagena 이중창", "#소프라노 #오페라")),
 ("2026-12-09-1","2026-12-09T20:00:00-05:00","12/9(수) 오후 8:00","카루셀 4장","create_carousel_post","앙상블 메누하: 피아노 트리오",
  cap("피아노, 바이올린, 첼로. 앙상블 메누하가 함께합니다.\n부에노스아이레스의 겨울은 생각보다 뜨겁습니다. Piazzolla – Invierno Porteño.\n\n피아노 양지혜 · 메네스 음대 석사, 카네기홀·앨리스 털리홀 연주, 글로리아 찬양대 반주자\n바이올린 진찬희 · 줄리어드 예비학교 전액장학생·악장, 2025 협주곡 콩쿠르 우승 (Kreisler – Liebesleid)\n첼로 진은애 · 커티스 음악원 AD, 줄리어드 석사, 카네기홀·케네디센터 연주 (Amor Dei)", "#앙상블메누하 #EnsembleMenuha #피아졸라")),
 ("2026-12-10-1","2026-12-10T20:00:00-05:00","12/10(목) 오후 8:00","카루셀 3장","create_carousel_post","곡 이야기: O Holy Night",
  cap("「O Holy Night」는 원래 프랑스어 노래였습니다.\n\n1847년 시인 플라시드 카포가 쓴 「Minuit, chrétiens」(자정, 그리스도인들이여)에 발레 「지젤」의 작곡가 아돌프 아당이 곡을 붙였고, 1855년 미국의 존 설리번 드와이트가 영어로 옮기며 온 세상의 성탄 노래가 되었습니다.\n\n바다를 건너온 노래를, 바다를 건너온 우리가 부릅니다. 피날레, 테너 박종현과 로즐린 글로리아 찬양대.\n저장해 두고 성탄 전야에 꺼내 보세요.", "#OHolyNight #곡이야기 #캐럴")),
 ("2026-12-11-1","2026-12-11T20:00:00-05:00","12/11(금) 오후 8:00","이미지 1장","create_image_post","유튜브 생중계 안내",
  cap("멀리 계셔도 같은 밤.\n한국의 가족, 다른 주의 친구, 감기 걸린 집사님까지 교회 유튜브로 함께 보실 수 있습니다.\n\nYouTube @roslynkoreanmethodistchurch\n12월 20일 주일 오후 6:30 (뉴욕) · 한국 12월 21일 월 오전 8:30\n\n한국에 계신 가족에게 이 게시물을 보내 주세요.", "#생중계 #유튜브")),
 ("2026-12-12-1","2026-12-12T20:00:00-05:00","12/12(토) 오후 8:00","카루셀 2장","create_carousel_post","곡 이야기: Nessun Dorma",
  cap("“아무도 잠들지 말라”가 왜 성탄 음악회에?\n\n푸치니의 마지막 오페라 「투란도트」의 아리아 「Nessun Dorma」. 밤새 잠들 수 없는 사람의 노래는 “새벽이 오면 나는 이기리라(Vincerò!)”는 확신으로 끝납니다.\n낯선 땅의 긴 밤을 지나온 우리의 이야기와 닮았습니다.\n\n12월 20일, 테너 박종현이 부릅니다.", "#NessunDorma #푸치니 #곡이야기")),
 ("2026-12-13-S1","2026-12-13T10:00:00-05:00","12/13(주일) 오전 10:00","스토리","create_story","주일 예배 초대",None),
 ("2026-12-13-1","2026-12-13T20:00:00-05:00","12/13(주일) 오후 8:00","이미지 1장","create_image_post","D-7",
  cap("D-7. 다음 주일 저녁, 교회에 불이 켜집니다.\n합창, 오페라 싱어, 연극, 그리고 공연 후 다과.\n\n달력에 동그라미 치셨나요? 같이 올 분에게 이 게시물을 보내 주세요.")),
 ("2026-12-14-1","2026-12-14T20:00:00-05:00","12/14(월) 오후 8:00","카루셀 2장","create_carousel_post","글로리아 찬양대가 부르는 여덟 곡",
  cap("16곡 중 여덟 곡을 로즐린 글로리아 찬양대가 함께합니다. 요즘 연습이 좀 길어졌습니다.\n\nCome, Adore the Newborn King!\nEsta Noche (테너 박종현과)\nNos Galan (소프라노 송가은과)\nCradle Song\nAll Glory Be to God on High!\nRise Up, Shepherd, Go Tell It!\nO Holy Night (테너 박종현과)\nRutter – Rejoice and Be Merry", "#글로리아찬양대 #찬양대")),
 ("2026-12-15-1","2026-12-15T20:00:00-05:00","12/15(화) 오후 8:00","이미지 1장","create_image_post","음악감독 진요셉",
  cap("「낯선 땅, 거룩한 밤」 음악감독 진요셉 Joseph Jin.\n바이올리니스트이자 지휘자. 서울대학교를 졸업하고 메네스 음대에서 공부했으며, 2022년부터 로즐린 글로리아 찬양대를 이끌고 있습니다. 카네기홀, 앨리스 털리홀, 일본 산토리홀 등에서 연주했습니다.\n\n연습 끝나면 다과부터 챙기는 지휘자입니다.", "#음악감독 #지휘자")),
 ("2026-12-16-S1","2026-12-16T13:00:00-05:00","12/16(수) 오후 1:00","스토리","create_story","D-4 생중계",None),
 ("2026-12-16-1","2026-12-16T20:00:00-05:00","12/16(수) 오후 8:00","카루셀 2장","create_carousel_post","담임목사 초대의 글",
  cap("하늘에는 영광, 땅에는 평화.\n“지극히 높은 곳에서는 하나님께 영광이요 땅에서는 하나님이 기뻐하신 사람 중에 평화로다” (누가복음 2:14)\n\n“단지 음악회가 아닌 찬양을 통한 예배로, 우리를 구원하신 하나님의 놀라운 사랑에 감사하고 찬송하며 예수 그리스도께 경배드리고자 합니다. 예수 성탄의 축복이 여러분의 모든 가정에 충만하시기를 바랍니다.”\n담임목사 김사무엘", "#성탄 #초대")),
 ("2026-12-17-1","2026-12-17T20:00:00-05:00","12/17(목) 오후 8:00","이미지 1장","create_image_post","English: Concert for Our Neighbors",
  "You are invited to a Christmas concert for our neighbors.\n\nChoir, opera singers and theatre, sixteen songs telling one story: from loneliness in a strange land, through the love of neighbors, to the joy of Christmas.\n\nSunday, December 20, 6:30 PM (doors at 6:00)\nRoslyn Korean Methodist Church\n108 Warner Ave, Roslyn Heights, NY 11577\nFree admission · All are welcome · Refreshments to follow\nAbout 80 minutes, no intermission. Also streamed live on YouTube @roslynkoreanmethodistchurch\n\n이웃 미국인 친구에게 이 게시물을 보내 주세요.\n\n#RoslynHeights #LongIsland #ChristmasConcert #FreeConcert #LongIslandEvents #NassauCounty #로즐린한인교회 #로즐린크리스마스콘서트"),
 ("2026-12-18-1","2026-12-18T20:00:00-05:00","12/18(금) 오후 8:00","카루셀 2장","create_carousel_post","처음 오시는 분께 Q&A",
  cap("처음 오시는 분께, 이것만 알면 됩니다.\n\n언제? 오후 6시부터 입장, 6시 30분 시작\n얼마나? 약 80분, 인터미션 없이\n표는? 필요 없습니다. 전석 초대, 헌금은 자유\n끝나고는? 아래층에서 다과\n못 가면? 교회 유튜브 생중계\n\n드레스 코드는 하나, 따뜻하게.")),
 ("2026-12-19-S1","2026-12-19T13:00:00-05:00","12/19(토) 오후 1:00","스토리","create_story","D-1",None),
 ("2026-12-19-1","2026-12-19T20:00:00-05:00","12/19(토) 오후 8:00","이미지 1장","create_image_post","내일입니다",
  cap("내일입니다.\n낯선 땅에서 맞는 가장 따뜻한 밤, 함께해요.\n\n오전 11시 성탄 축하 주일예배, 저녁 6시 30분 크리스마스 콘서트. 내일은 성탄을 두 번 축하하는 날입니다.")),
 ("2026-12-20-S1","2026-12-20T10:00:00-05:00","12/20(주일) 오전 10:00","스토리","create_story","당일: 성탄을 두 번 축하하는 날",None),
 ("2026-12-20-S2","2026-12-20T13:00:00-05:00","12/20(주일) 오후 1:00","스토리","create_story","당일: 오늘 저녁 6:30",None),
]
