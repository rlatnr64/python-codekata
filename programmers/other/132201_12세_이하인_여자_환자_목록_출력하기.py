# 12세 이하인 여자 환자 목록 출력하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/132201
# 작성자: 김수인
# 작성일: 2026. 12. 03. 16:23:38

SELECT
    PT_NAME,
    PT_NO,
    GEND_CD,
    AGE,
    CASE 
        WHEN TLNO IS NULL THEN 'NONE'
        ELSE TLNO
    END AS TLNO
FROM PATIENT
WHERE 
    GEND_CD = 'W'
    AND AGE <= 12
ORDER BY AGE DESC, PT_NAME ASC;