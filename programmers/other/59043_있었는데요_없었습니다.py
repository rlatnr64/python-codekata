# 있었는데요 없었습니다
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/59043
# 작성자: 김수인
# 작성일: 2026. 12. 30. 17:49:30

SELECT
    I.ANIMAL_ID,
    I.NAME
FROM ANIMAL_INS I
INNER JOIN ANIMAL_OUTS O
    ON I.ANIMAL_ID = O.ANIMAL_ID
WHERE I.DATETIME > O.DATETIME
ORDER BY I.DATETIME