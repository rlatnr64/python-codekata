# 배열 원소의 길이
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120854
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 28. 18:14:07

def solution(strlist):
    answer = []
    for i in strlist:
        i = len(i)
        answer += [i]
    return answer