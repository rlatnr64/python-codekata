# 아이스 아메리카노
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120819
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 29. 17:09:18

def solution(money):
    a = money // 5500
    answer = [a,money-(a*5500) ]
    return answer