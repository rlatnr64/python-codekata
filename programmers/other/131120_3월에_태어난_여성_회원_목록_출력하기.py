# 3월에 태어난 여성 회원 목록 출력하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/131120
# 작성자: 김수인
# 작성일: 2026. 12. 10. 17:07:43

SELECT 
    MEMBER_ID,
    MEMBER_NAME,
    GENDER,
    DATE_OF_BIRTH
FROM MEMBER_PROFILE
WHERE 
    MONTH(DATE_OF_BIRTH) = 3
    AND GENDER = 'W'
    AND TLNO IS NOT NULL