# DATETIME에서 DATE로 형 변환
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/59414
# 작성자: 김수인
# 작성일: 2026. 12. 01. 15:58:12

SELECT
    ANIMAL_ID,
    NAME,
    DATE(DATETIME) AS '날짜'
FROM ANIMAL_INS