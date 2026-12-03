# 조건에 맞는 도서 리스트 출력하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/144853
# 작성자: 김수인
# 작성일: 2026. 12. 03. 16:32:17

SELECT BOOK_ID, PUBLISHED_DATE
FROM BOOK
WHERE
    YEAR(PUBLISHED_DATE)=2021
    AND CATEGORY = '인문'
ORDER BY PUBLISHED_DATE ASC