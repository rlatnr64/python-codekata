# 오랜 기간 보호한 동물(2)
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/59411
# 작성자: 김수인
# 작성일: 2026. 12. 31. 21:20:47

SELECT
    I.ANIMAL_ID,
    I.NAME
FROM ANIMAL_INS I
LEFT JOIN ANIMAL_OUTS O
    ON I.ANIMAL_ID=O.ANIMAL_ID
WHERE DATEDIFF(O.DATETIME,I.DATETIME)
ORDER BY DATEDIFF(O.DATETIME,I.DATETIME) DESC
LIMIT 2