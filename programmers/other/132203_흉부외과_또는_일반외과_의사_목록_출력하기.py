# 흉부외과 또는 일반외과 의사 목록 출력하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/132203
# 작성자: 김수인
# 작성일: 2026. 12. 01. 16:01:42

SELECT
    DR_NAME,
    DR_ID,
    MCDP_CD,
    HIRE_YMD
FROM DOCTOR
WHERE MCDP_CD IN('CS', 'GS')
ORDER BY HIRE_YMD DESC, DR_NAME ASC;