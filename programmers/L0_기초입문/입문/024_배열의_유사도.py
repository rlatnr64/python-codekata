# 배열의 유사도
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120903
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 10. 17:27:48

def solution(s1, s2):
    answer = 0
    for i in s1:
        for j in s2:
            if i == j:
                answer += 1
    return answer

# 집합으로 푸는 법
# def solution(s1, s2):
#   return len(set(s1)&set(s2));