# 가격이 제일 비싼 식품의 정보 출력하기
# 프로그래머스 (unknown)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/131115
# 작성자: 김수인
# 작성일: 2026. 12. 01. 16:11:35

SELECT *
FROM FOOD_PRODUCT
WHERE PRICE = (SELECT MAX(PRICE) FROM FOOD_PRODUCT)