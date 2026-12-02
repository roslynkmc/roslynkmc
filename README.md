# ig-media (로즐린한인교회 인스타그램 이미지 전용 브랜치)

웹사이트(main)와 분리된 브랜치. 인스타그램 @roslyn_kmc 게시용 이미지의 공개 URL을 만들기 위해 쓴다.
공개 URL: https://raw.githubusercontent.com/roslynkmc/roslynkmc/<커밋SHA>/<경로>

- approved/<게시ID>/ : 요셉 님이 채팅에서 승인한 게시 이미지 + caption.txt + manifest.json (바꾸지 않는다)
- drafts/<주차>/     : 주간 작업이 만든 초안 이미지
- posted/<게시ID>/   : 세션에서 바로 게시한 것의 기록
- template/build.py  : 이미지 생성기 (HTML -> 헤드리스 크롬 -> JPEG). 색·글꼴은 roslynkmc.com과 같다
- template/src/      : 생성기가 쓰는 사진 (웹사이트 img/ 에서 복사)

main 브랜치(웹사이트)는 이 작업에서 절대 고치지 않는다.
