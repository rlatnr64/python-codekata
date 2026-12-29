# 문자 반복 출력하기
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120825
# 알고리즘: 기초
# 작성자: 김수인
# 작성일: 2026. 12. 29. 17:42:12

def solution(my_string, n):
    answer = ''
    for i in my_string:
        answer += i*n
    return answer