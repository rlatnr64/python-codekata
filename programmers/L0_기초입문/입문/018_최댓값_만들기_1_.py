# 최댓값 만들기(1)
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120847
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 01. 16:36:04

def solution(numbers):
    answer = sorted(numbers)[-1] * sorted(numbers)[-2]
    return answer