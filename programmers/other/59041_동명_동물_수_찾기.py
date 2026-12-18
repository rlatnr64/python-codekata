# 동명 동물 수 찾기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/59041
# 작성자: 김수인
# 작성일: 2026. 12. 18. 16:58:11

SELECT
    NAME,
    COUNT(NAME)
FROM ANIMAL_INS
WHERE NAME IS NOT NULL
GROUP BY NAME
HAVING COUNT(*) >= 2
ORDER BY NAME