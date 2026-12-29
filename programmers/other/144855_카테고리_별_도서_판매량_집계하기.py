# 카테고리 별 도서 판매량 집계하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/144855
# 작성자: 김수인
# 작성일: 2026. 12. 29. 16:05:14

SELECT
    B.CATEGORY,
    SUM(SALES) TATAL_SALES
FROM BOOK B
LEFT JOIN BOOK_SALES BS
    ON B.BOOK_ID = BS.BOOK_ID
WHERE BS.SALES_DATE LIKE '2022-01%'
GROUP BY B.CATEGORY
ORDER BY B.CATEGORY