# 조건에 맞는 회원수 구하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/131535
# 작성자: 김수인
# 작성일: 2026. 12. 03. 16:17:48

SELECT COUNT(*) AS USERS
FROM USER_INFO
WHERE YEAR(JOINED)=2021 AND AGE >= 20 AND AGE <= 29