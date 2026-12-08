"""06, 07 노트북이 같이 쓰는 '채점'과 '순위표 기록' 함수.

- 위험 점수가 높은 댓글부터 줄을 세우고, 위에서 k건 중 실제 악플이 몇 %인지 셉니다 (Precision@k).
- 결과를 프로젝트 맨 위 폴더의 scoreboard.csv 에 한 줄씩 덧붙입니다.
"""
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score

SCOREBOARD = Path('..') / 'scoreboard.csv'
COLUMNS = ['기록시각', '노트북', '이름', '구분', '학습데이터', '평가데이터',
           'Precision@50', 'Precision@100', 'AP', '메모']


def precision_at_k(y_true, score, k):
    """위험 점수 상위 k건 중 실제 악플 비율.

    점수가 똑같으면 원래 순서(행 번호가 작은 쪽)를 먼저 둡니다(stable 정렬).
    그래서 누가 돌려도 같은 50건이 뽑힙니다.
    """
    y_true = np.asarray(y_true)
    order = np.argsort(-np.asarray(score, dtype=float), kind='stable')  # 큰 점수부터
    return float(y_true[order[:k]].mean())


def evaluate(y_true, score):
    """순위표에 적을 점수 3개를 한꺼번에 계산합니다.

    - Precision@50 : 1순위 지표. 모더레이터가 맨 먼저 볼 50건의 정확도
    - Precision@100: 50건이 너무 쉬워 모두 1.0 이 나올 때 비교용
    - AP(평균 정밀도): 순위 전체가 얼마나 잘 세워졌는지 보는 보조 지표 (1.0 이 최고)
    """
    return {
        'Precision@50': round(precision_at_k(y_true, score, 50), 4),
        'Precision@100': round(precision_at_k(y_true, score, 100), 4),
        'AP': round(float(average_precision_score(y_true, score)), 4),
    }


def append_score(notebook, name, kind, metrics, memo='',
                 train_data='train_clean.csv', eval_data='valid.csv'):
    """scoreboard.csv 에 결과 한 줄을 덧붙입니다. 파일이 없으면 제목 줄과 함께 새로 만듭니다."""
    row = {'기록시각': datetime.now().strftime('%Y-%m-%d %H:%M'), '노트북': notebook,
           '이름': name, '구분': kind, '학습데이터': train_data, '평가데이터': eval_data,
           **metrics, '메모': memo}
    pd.DataFrame([row], columns=COLUMNS).to_csv(
        SCOREBOARD, mode='a', header=not SCOREBOARD.exists(), index=False)
    return row
