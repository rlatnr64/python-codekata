# 입양 시각 구하기(1)
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/59412
# 작성자: 김수인
# 작성일: 2026. 12. 23. 17:47:32

SELECT
    HOUR(DATETIME) AS HOUR,
    COUNT(*)
FROM ANIMAL_OUTS
WHERE HOUR(DATETIME) > 8 AND HOUR(DATETIME) < 20
GROUP BY HOUR
ORDER BY HOUR