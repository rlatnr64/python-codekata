# n의 배수 고르기
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120905
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 28. 18:00:39

def solution(n, numlist):
    answer = []
    for i in numlist:
        if i % n == 0:
            answer += [i]
    return answer